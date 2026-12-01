"""
AWS TikTok Bot — Daily Orchestrator
Generates one AWS service video per day and uploads to TikTok @......rabinnnn

Run modes:
  python3 main.py                    # same as --once
  python3 main.py --once             # one idempotent run, then exit (systemd timer / cron)
  python3 main.py --once --force     # run even if a video was already posted today
  python3 main.py --mark-published   # record the pending video as published (you posted it)
  python3 main.py --daemon           # run now, then keep running and repeat daily at UPLOAD_TIME

What a --once run does (safe to start several times a day):
  1. Takes logs/run.lock so two runs never overlap.
  2. If a video was already published today (local date) -> "already posted today", no API calls.
  3. Else if a created video was never published -> retry only the upload of that MP4 + caption.
  4. Else -> full pipeline: script, voice, subtitles, background, video, upload.

Creator: Rabin Mishra | rabinmishra.com.np | github.com/Rabin-Mishra
"""

import os
import sys
import fcntl
import logging
import asyncio
import argparse
from contextlib import contextmanager
from datetime import datetime
from pathlib import Path
from logging.handlers import RotatingFileHandler

import time

import schedule
from dotenv import load_dotenv

from config import OWNER_NAME, TIKTOK_HANDLE, PORTFOLIO_SHORT, SERIES_LENGTH
from services import (
    tracker,
    notifier,
    script_generator,
    voiceover,
    subtitle_generator,
    background_generator,
    video_composer,
    uploader,
)

load_dotenv()

# ---- Logging: rotating file + console ----
Path("logs").mkdir(exist_ok=True)
_handler = RotatingFileHandler("logs/pipeline.log", maxBytes=5*1024*1024, backupCount=3)
_handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s"))
_console = logging.StreamHandler()
_console.setFormatter(logging.Formatter("[%(levelname)s] %(message)s"))
logging.basicConfig(level=logging.INFO, handlers=[_handler, _console])
logger = logging.getLogger("main")

LOCK_FILE = Path("logs/run.lock")

# Exit codes (the systemd unit treats anything but 0 as a failed run)
EXIT_OK = 0              # published, or already posted today
EXIT_ERROR = 1           # pipeline error (or another run holds the lock)
EXIT_NOT_PUBLISHED = 2   # video created but the upload failed / was not confirmed


class RunLockedError(RuntimeError):
    """Another run already holds logs/run.lock."""


@contextmanager
def run_lock(path: str | Path = LOCK_FILE):
    """Exclusive, non-blocking lock so two runs can never overlap."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    f = open(path, "w")
    try:
        fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        f.close()
        raise RunLockedError(f"another run holds {path}")
    try:
        f.write(str(os.getpid()))
        f.flush()
        yield
    finally:
        fcntl.flock(f, fcntl.LOCK_UN)
        f.close()


def _upload(video_path: str, caption: str) -> str:
    """Run the uploader; any unexpected exception counts as a failed upload."""
    logger.info(f"Uploading to TikTok {TIKTOK_HANDLE}: {video_path}")
    try:
        return asyncio.run(uploader.upload_with_status(video_path, caption))
    except Exception as e:
        logger.error(f"Uploader raised: {e}", exc_info=True)
        return uploader.UPLOAD_FAILED


def _print_result(day, service_label, video_path, caption_path, status, duration=None) -> None:
    stats = tracker.get_stats()
    published = status == uploader.UPLOAD_PUBLISHED
    print("\n" + "=" * 60)
    if published:
        print(f"✅  PUBLISHED — DAY {day}/{SERIES_LENGTH}")
    else:
        print(f"⚠️  CREATED, NOT PUBLISHED — DAY {day}/{SERIES_LENGTH} (upload: {status})")
    print(f"📦  Service:   {service_label}")
    print(f"🎬  Video:     {video_path}")
    if duration is not None:
        print(f"⏱   Duration:  {duration:.1f}s")
    print(f"📝  Caption:   {caption_path}")
    print(f"📊  Progress:  {stats['done']}/{stats['total']} ({stats['completion_percentage']}%)")
    print(f"🔥  Streak:    {stats['streak']} days")
    print("=" * 60 + "\n")


def _finish_upload(entry_name: str, day, label: str, video_path: str, caption: str,
                   caption_path: str, status: str, duration=None) -> int:
    """Record the upload outcome, print manual steps if needed, return the exit code."""
    tracker.record_upload(entry_name, status)
    if status == uploader.UPLOAD_PUBLISHED:
        notifier.notify_published(entry_name, day)
    elif status == uploader.UPLOAD_SESSION_EXPIRED:
        notifier.notify_session_expired()
    elif status == uploader.UPLOAD_UNCONFIRMED:
        notifier.notify_unconfirmed(entry_name)
    else:
        notifier.notify_upload_failed(entry_name, day, status)
    if status != uploader.UPLOAD_PUBLISHED:
        logger.warning(f"Not published (status={status}) — showing manual upload instructions...")
        uploader.save_locally(video_path, caption, entry_name, caption_path=caption_path)
    _print_result(day, label, video_path, caption_path, status, duration)
    return EXIT_OK if status == uploader.UPLOAD_PUBLISHED else EXIT_NOT_PUBLISHED


def run_full_pipeline() -> int:
    """
    Full pipeline: tracker → script → audio → subtitles → background → video → upload.
    The video is recorded as created (uploaded=false) before the upload starts, so a
    later run can retry just the upload. Errors before that are marked failed and the
    same service is retried by the next run.
    """
    service      = tracker.get_next_service()
    day          = tracker.get_day_number()
    service_name = service["name"]
    date_str     = datetime.now().strftime("%Y%m%d")

    logger.info(f"Day {day}/{SERIES_LENGTH} | Service: {service_name} | Category: {service.get('category','')}")

    for sub in ("audio", "subtitles", "frames", "videos"):
        Path(f"output/{sub}").mkdir(parents=True, exist_ok=True)

    audio_path    = f"output/audio/{date_str}_{service_name}.mp3"
    subtitle_path = f"output/subtitles/{date_str}_{service_name}.srt"
    bg_path       = f"output/frames/{date_str}_{service_name}_bg.png"
    video_path    = f"output/videos/{date_str}_{service_name}.mp4"
    caption_path  = f"output/videos/{date_str}_{service_name}_caption.txt"

    try:
        logger.info("Step 1/5 — Generating script with Gemini 2.5 Flash...")
        script_data = script_generator.generate_script(service)
        wc = len(script_data["script"].split())
        logger.info(f"  Script: {wc} words | Title: {script_data['title']}")

        logger.info("Step 2/5 — Generating voiceover with ElevenLabs (Adam voice)...")
        audio_path, duration = voiceover.generate_voiceover(script_data["script"], audio_path)
        logger.info(f"  Audio: {duration:.1f}s")

        logger.info("Step 3/5 — Generating .srt subtitles...")
        subtitle_path = subtitle_generator.generate_subtitles(
            script_data["script"], duration, subtitle_path
        )

        logger.info("Step 4/5 — Generating background PNG...")
        bg_path = background_generator.generate_background(service, bg_path)

        logger.info("Step 5/5 — Composing video with FFmpeg (30-60s)...")
        video_path = video_composer.compose_video(
            service, script_data, audio_path, subtitle_path, bg_path, video_path, day
        )
        logger.info(f"  Video: {video_path}")

        # Caption with the real day number; then record the video as created
        caption_final = script_data["caption"].replace("{DAY_NUMBER}", str(day))
        Path(caption_path).write_text(caption_final, encoding="utf-8")
        tracker.mark_completed(service_name, video_path, uploaded=False, caption_path=caption_path)

    except Exception as e:
        logger.error(f"PIPELINE FAILED for {service_name}: {e}", exc_info=True)
        tracker.mark_failed(service_name, str(e))
        notifier.notify_pipeline_error(service_name, e)
        print(f"\n❌ Pipeline failed for {service_name}.")
        print(f"   Error: {e}")
        print("   Full details: logs/pipeline.log\n")
        return EXIT_ERROR

    status = _upload(video_path, caption_final)
    code = _finish_upload(service_name, day, service["full_name"], video_path, caption_final,
                          caption_path, status, duration)
    logger.info(f"PIPELINE DONE: Day {day} | {service_name} | {duration:.1f}s | upload={status}")
    return code


def retry_pending_upload(entry: dict, force: bool = False) -> int:
    """Upload an already-created video again, without regenerating anything."""
    name = entry["name"]
    video_path = entry["video_path"]
    caption_path = entry.get("caption_path") or tracker.default_caption_path(video_path)

    if not (Path(video_path).exists() and Path(caption_path).exists()):
        logger.warning(f"{name}: video or caption file is missing ({video_path}); generating it again")
        tracker.requeue(name)
        return run_full_pipeline()

    if entry.get("upload_status") == uploader.UPLOAD_UNCONFIRMED and not force:
        # Post was clicked last time but TikTok never confirmed it. Retrying
        # automatically could publish the same video twice, so wait for a human.
        logger.error(
            f"{name}: the last attempt clicked Post but was not confirmed. Check TikTok; if it is "
            "live run `python main.py --mark-published`, otherwise `python main.py --once --force`."
        )
        notifier.notify_unconfirmed(name)
        return EXIT_NOT_PUBLISHED

    logger.info(f"Retrying only the upload of {name} (created {entry.get('date', '?')}); no API calls")
    caption = Path(caption_path).read_text(encoding="utf-8")
    status = _upload(video_path, caption)
    return _finish_upload(name, entry.get("day", "?"), name, video_path, caption, caption_path, status)


def run_once(force: bool = False) -> int:
    """One idempotent run (see module docstring). Returns the process exit code."""
    logger.info("=" * 60)
    logger.info(f"RUN START: {datetime.now().isoformat()} (local date {tracker.local_today()})")
    tracker.initialize_tracker()

    posted = tracker.uploaded_today()
    if posted and not force:
        msg = f"Already posted today ({posted['name']}); nothing to do"
        logger.info(msg)
        print(f"\n✅ {msg}\n")
        return EXIT_OK

    pending = tracker.pending_upload()
    if pending:
        return retry_pending_upload(pending, force=force)
    return run_full_pipeline()


def run_locked(force: bool = False) -> int:
    """run_once() under logs/run.lock."""
    try:
        with run_lock():
            return run_once(force=force)
    except RunLockedError:
        logger.warning("Another run is already in progress (logs/run.lock held); exiting")
        return EXIT_ERROR


def mark_pending_published() -> int:
    """For a video you confirmed (or posted) by hand: record it as published."""
    with run_lock():
        tracker.initialize_tracker()
        pending = tracker.pending_upload()
        if not pending:
            print("Nothing pending: every created video is already recorded as published.")
            return EXIT_OK
        tracker.record_upload(pending["name"], uploader.UPLOAD_PUBLISHED)
        print(f"Recorded {pending['name']} as published today.")
        return EXIT_OK


def parse_args(argv=None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="AWS TikTok Bot — daily AWS explainer videos")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--once", action="store_true",
                      help="one idempotent run, then exit (default; use with a systemd timer or cron)")
    mode.add_argument("--daemon", action="store_true",
                      help="run now, then stay running and repeat daily at UPLOAD_TIME")
    mode.add_argument("--mark-published", action="store_true",
                      help="record the pending (created, unpublished) video as published, without uploading")
    parser.add_argument("--force", action="store_true",
                        help="run even if a video was already posted today (manual use)")
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    if args.mark_published:
        return mark_pending_published()

    tracker.initialize_tracker()
    stats = tracker.get_stats()
    upload_time = os.getenv("UPLOAD_TIME", "09:00")

    print("\n🚀 AWS TikTok Bot")
    print(f"👤 Creator:   {OWNER_NAME} | {TIKTOK_HANDLE}")
    print(f"🌐 Portfolio: {PORTFOLIO_SHORT}")
    if args.daemon:
        print(f"📅 Schedule:  Daily at {upload_time} (local time)")
    else:
        print(f"📅 Mode:      single run (--once{' --force' if args.force else ''})")
    print(f"📊 Progress:  {stats['done']}/{stats['total']} services ({stats['completion_percentage']}%)")
    print(f"🔥 Streak:    {stats['streak']} days")
    print(f"🏁 Est. done: {stats['estimated_finish_date']}")

    code = run_locked(force=args.force)

    if not args.daemon:
        return code

    # Daemon mode: schedule daily runs and keep the process alive
    schedule.every().day.at(upload_time).do(run_locked)
    logger.info(f"Scheduler active — next run at {upload_time} daily")

    while True:
        schedule.run_pending()
        time.sleep(60)


if __name__ == "__main__":
    sys.exit(main())
