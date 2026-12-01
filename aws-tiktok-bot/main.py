"""
AWS TikTok Bot — Daily Orchestrator
Generates one AWS service video per day and uploads to TikTok @......rabinnnn

Run modes:
  python3 main.py            # same as --once: run the pipeline one time and exit
  python3 main.py --once     # for a systemd timer or cron (no duplicate posts on restart)
  python3 main.py --daemon   # run now, then keep running and repeat daily at UPLOAD_TIME

Creator: Rabin Mishra | rabinmishra.com.np | github.com/Rabin-Mishra
"""

import os, sys, logging, asyncio, argparse
from datetime import datetime
from pathlib import Path
from logging.handlers import RotatingFileHandler

import schedule, time
from dotenv import load_dotenv

from config import OWNER_NAME, TIKTOK_HANDLE, PORTFOLIO_SHORT, SERIES_LENGTH

load_dotenv()

# ---- Logging: rotating file + console ----
Path("logs").mkdir(exist_ok=True)
_handler = RotatingFileHandler("logs/pipeline.log", maxBytes=5*1024*1024, backupCount=3)
_handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(name)s: %(message)s"))
_console = logging.StreamHandler()
_console.setFormatter(logging.Formatter("[%(levelname)s] %(message)s"))
logging.basicConfig(level=logging.INFO, handlers=[_handler, _console])
logger = logging.getLogger("main")

# ---- Import all pipeline modules ----
from services import (
    tracker,
    script_generator,
    voiceover,
    subtitle_generator,
    background_generator,
    video_composer,
    uploader,
)


def run_daily_pipeline() -> bool:
    """
    Full pipeline: tracker → script → audio → subtitles → background → video → upload.
    Each step is independently logged.
    On failure: error is logged, service is marked failed, bot continues next day.
    Returns True if the video was created, False if any step raised.
    """
    logger.info("=" * 60)
    logger.info(f"PIPELINE START: {datetime.now().isoformat()}")

    # ---- Determine today's service ----
    tracker.initialize_tracker()
    # get_next_service() archives the progress file and restarts the series
    # by itself once every service has been covered.
    service = tracker.get_next_service()

    day          = tracker.get_day_number()
    service_name = service["name"]
    date_str     = datetime.now().strftime("%Y%m%d")

    logger.info(f"Day {day}/{SERIES_LENGTH} | Service: {service_name} | Category: {service.get('category','')}")

    # ---- File paths for this run ----
    # Ensure folders exist
    Path("output/audio").mkdir(parents=True, exist_ok=True)
    Path("output/subtitles").mkdir(parents=True, exist_ok=True)
    Path("output/frames").mkdir(parents=True, exist_ok=True)
    Path("output/videos").mkdir(parents=True, exist_ok=True)

    audio_path    = f"output/audio/{date_str}_{service_name}.mp3"
    subtitle_path = f"output/subtitles/{date_str}_{service_name}.srt"
    bg_path       = f"output/frames/{date_str}_{service_name}_bg.png"
    video_path    = f"output/videos/{date_str}_{service_name}.mp4"
    caption_path  = f"output/videos/{date_str}_{service_name}_caption.txt"

    try:
        # STEP 1: Generate script
        logger.info("Step 1/5 — Generating script with Gemini 2.5 Flash...")
        script_data = script_generator.generate_script(service)
        wc = len(script_data["script"].split())
        logger.info(f"  Script: {wc} words | Title: {script_data['title']}")

        # STEP 2: Generate voiceover
        logger.info("Step 2/5 — Generating voiceover with ElevenLabs (Adam voice)...")
        audio_path, duration = voiceover.generate_voiceover(script_data["script"], audio_path)
        logger.info(f"  Audio: {duration:.1f}s")

        # STEP 3: Generate subtitles
        logger.info("Step 3/5 — Generating .srt subtitles...")
        subtitle_path = subtitle_generator.generate_subtitles(
            script_data["script"], duration, subtitle_path
        )
        logger.info(f"  Subtitles: {subtitle_path}")

        # STEP 4: Generate background
        logger.info("Step 4/5 — Generating background PNG...")
        bg_path = background_generator.generate_background(service, bg_path)
        logger.info(f"  Background: {bg_path}")

        # STEP 5: Compose video
        logger.info("Step 5/5 — Composing video with FFmpeg (30-60s)...")
        video_path = video_composer.compose_video(
            service, script_data, audio_path, subtitle_path, bg_path, video_path, day
        )
        logger.info(f"  Video: {video_path}")

        # Save caption file (replace {DAY_NUMBER} placeholder with real day)
        caption_final = script_data["caption"].replace("{DAY_NUMBER}", str(day))
        Path(caption_path).write_text(caption_final, encoding="utf-8")

        # STEP 6: Upload to TikTok
        logger.info(f"Uploading to TikTok {TIKTOK_HANDLE}...")
        upload_success = asyncio.run(uploader.upload_to_tiktok(video_path, caption_final))

        if not upload_success:
            logger.warning("Auto-upload failed — showing manual upload instructions...")
            uploader.save_locally(video_path, caption_final, service_name)

        # Mark the video as created; record whether TikTok confirmed the upload
        tracker.mark_completed(service_name, video_path, uploaded=upload_success)

        stats = tracker.get_stats()

        print("\n" + "=" * 60)
        print(f"✅  DAY {day}/{SERIES_LENGTH} COMPLETE!")
        print(f"📦  Service:   {service['full_name']}")
        print(f"🎬  Video:     {video_path}")
        print(f"⏱   Duration:  {duration:.1f}s")
        print(f"📤  TikTok:    {'✅ Auto-uploaded' if upload_success else '⚠️  Manual upload needed'}")
        print(f"📝  Caption:   {caption_path}")
        print(f"📊  Progress:  {stats['done']}/{stats['total']} ({stats['completion_percentage']}%)")
        print(f"🔥  Streak:    {stats['streak']} days")
        print("=" * 60 + "\n")

        logger.info(f"PIPELINE SUCCESS: Day {day} | {service_name} | {duration:.1f}s")
        return True

    except Exception as e:
        logger.error(f"PIPELINE FAILED for {service_name}: {e}", exc_info=True)
        tracker.mark_failed(service_name, str(e))
        print(f"\n❌ Pipeline failed for {service_name}.")
        print(f"   Error: {e}")
        print(f"   Full details: logs/pipeline.log\n")
        return False


def parse_args(argv=None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="AWS TikTok Bot — daily AWS explainer videos")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--once", action="store_true",
                      help="run the pipeline one time and exit (default; use with a systemd timer or cron)")
    mode.add_argument("--daemon", action="store_true",
                      help="run now, then stay running and repeat daily at UPLOAD_TIME")
    return parser.parse_args(argv)


def main(argv=None) -> int:
    args = parse_args(argv)
    tracker.initialize_tracker()
    stats = tracker.get_stats()
    upload_time = os.getenv("UPLOAD_TIME", "09:00")

    print("\n🚀 AWS TikTok Bot")
    print(f"👤 Creator:   {OWNER_NAME} | {TIKTOK_HANDLE}")
    print(f"🌐 Portfolio: {PORTFOLIO_SHORT}")
    if args.daemon:
        print(f"📅 Schedule:  Daily at {upload_time} (local time)")
    else:
        print("📅 Mode:      single run (--once)")
    print(f"📊 Progress:  {stats['done']}/{stats['total']} services ({stats['completion_percentage']}%)")
    print(f"🔥 Streak:    {stats['streak']} days")
    print(f"🏁 Est. done: {stats['estimated_finish_date']}")

    print("\n▶️  Running pipeline now...\n")
    ok = run_daily_pipeline()

    if not args.daemon:
        return 0 if ok else 1

    # Daemon mode: schedule daily runs and keep the process alive
    schedule.every().day.at(upload_time).do(run_daily_pipeline)
    logger.info(f"Scheduler active — next run at {upload_time} daily")

    while True:
        schedule.run_pending()
        time.sleep(60)


if __name__ == "__main__":
    sys.exit(main())
