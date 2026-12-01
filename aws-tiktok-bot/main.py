# OWNER METADATA
OWNER_NAME    = "Rabin Mishra"
TIKTOK_HANDLE = "@......rabinnnn"
GITHUB        = "https://github.com/Rabin-Mishra"
PORTFOLIO     = "https://rabinmishra.com.np/"
LINKEDIN      = "https://www.linkedin.com/in/rabin-mishra-3782ba214/"

"""
AWS TikTok Bot — Daily Orchestrator
Generates one AWS service video per day and uploads to TikTok @......rabinnnn

Schedule: runs daily at 09:00 local time (Asia/Kathmandu = Nepal)
Creator: Rabin Mishra | rabinmishra.com.np | github.com/Rabin-Mishra
"""

import os, logging, asyncio
from datetime import datetime
from pathlib import Path
from logging.handlers import RotatingFileHandler

import schedule, time
from dotenv import load_dotenv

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


def run_daily_pipeline():
    """
    Full pipeline: tracker → script → audio → subtitles → background → video → upload.
    Each step is independently logged.
    On failure: error is logged, service is marked failed, bot continues next day.
    """
    logger.info("=" * 60)
    logger.info(f"PIPELINE START: {datetime.now().isoformat()}")

    # ---- Determine today's service ----
    tracker.initialize_tracker()
    service = tracker.get_next_service()
    if not service:
        logger.info("All 365 services done! Restarting series from day 1...")
        tracker.initialize_tracker()
        service = tracker.get_next_service()

    day          = tracker.get_day_number()
    service_name = service["name"]
    date_str     = datetime.now().strftime("%Y%m%d")

    logger.info(f"Day {day}/365 | Service: {service_name} | Category: {service.get('category','')}")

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
        logger.info("Uploading to TikTok @......rabinnnn...")
        upload_success = asyncio.run(uploader.upload_to_tiktok(video_path, caption_final))

        if not upload_success:
            logger.warning("Auto-upload failed — showing manual upload instructions...")
            uploader.save_locally(video_path, caption_final, service_name)

        # Mark complete in tracker
        tracker.mark_completed(service_name, video_path)

        stats = tracker.get_stats()

        print("\n" + "=" * 60)
        print(f"✅  DAY {day}/365 COMPLETE!")
        print(f"📦  Service:   {service['full_name']}")
        print(f"🎬  Video:     {video_path}")
        print(f"⏱   Duration:  {duration:.1f}s")
        print(f"📤  TikTok:    {'✅ Auto-uploaded' if upload_success else '⚠️  Manual upload needed'}")
        print(f"📝  Caption:   {caption_path}")
        print(f"📊  Progress:  {stats['done']}/{stats['total']} ({stats['completion_percentage']}%)")
        print(f"🔥  Streak:    {stats['streak']} days")
        print("=" * 60 + "\n")

        logger.info(f"PIPELINE SUCCESS: Day {day} | {service_name} | {duration:.1f}s")

    except Exception as e:
        logger.error(f"PIPELINE FAILED for {service_name}: {e}", exc_info=True)
        tracker.mark_failed(service_name, str(e))
        print(f"\n❌ Pipeline failed for {service_name}.")
        print(f"   Error: {e}")
        print(f"   Full details: logs/pipeline.log\n")


if __name__ == "__main__":
    tracker.initialize_tracker()
    stats = tracker.get_stats()

    print("\n🚀 AWS TikTok Bot")
    print(f"👤 Creator:   Rabin Mishra | @......rabinnnn")
    print(f"🌐 Portfolio: rabinmishra.com.np")
    print(f"📅 Schedule:  Daily at {os.getenv('UPLOAD_TIME','09:00')} (Nepal time)")
    print(f"📊 Progress:  {stats['done']}/{stats['total']} services ({stats['completion_percentage']}%)")
    print(f"🔥 Streak:    {stats['streak']} days")
    print(f"🏁 Est. done: {stats['estimated_finish_date']}")

    print("\n▶️  Running pipeline now...\n")
    run_daily_pipeline()

    # Schedule daily runs
    upload_time = os.getenv("UPLOAD_TIME", "09:00")
    schedule.every().day.at(upload_time).do(run_daily_pipeline)
    logger.info(f"Scheduler active — next run at {upload_time} daily")

    while True:
        schedule.run_pending()
        time.sleep(60)
