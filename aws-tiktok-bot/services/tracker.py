"""
Progress Tracker — JSON state manager for the daily series
(one day per catalogue entry, SERIES_LENGTH days in total).
Uses atomic writes and file locking to prevent corruption on repeated runs.
When every service is done, the progress file is archived and the series restarts.

Each completed entry records the local date it was created ("date") and, once TikTok
confirms it, the local date it was published ("uploaded_on"). main.py uses these to
post at most once per day and to retry only the upload of a created-but-unpublished video.
"""

import json
import fcntl
import logging
from pathlib import Path
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

import config
from config import SERIES_LENGTH

logger = logging.getLogger(__name__)
PROGRESS_FILE = Path("logs/progress.json")


def local_now() -> datetime:
    """Current time in the configured TIMEZONE (default Asia/Kathmandu)."""
    return datetime.now(ZoneInfo(config.TIMEZONE))


def local_today() -> str:
    """Today's date in the configured TIMEZONE, as YYYY-MM-DD."""
    return local_now().date().isoformat()


def _read_progress() -> dict:
    """Read progress.json with shared file lock (safe for reads)."""
    with open(PROGRESS_FILE, "r") as f:
        fcntl.flock(f, fcntl.LOCK_SH)
        data = json.load(f)
        fcntl.flock(f, fcntl.LOCK_UN)
    return data


def _write_progress(data: dict) -> None:
    """
    Atomically write progress.json.
    Writes to .tmp file first, then renames — prevents corruption on crash.
    """
    tmp = PROGRESS_FILE.with_suffix(".tmp")
    with open(tmp, "w") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        json.dump(data, f, indent=2)
        f.flush()
        fcntl.flock(f, fcntl.LOCK_UN)
    tmp.rename(PROGRESS_FILE)


def initialize_tracker() -> None:
    """
    Initialize progress.json with all services from aws_services_list.
    Safe to call multiple times — skips if already initialized with data.
    """
    from services.aws_services_list import AWS_SERVICES
    PROGRESS_FILE.parent.mkdir(parents=True, exist_ok=True)

    if PROGRESS_FILE.exists():
        try:
            existing = _read_progress()
            if existing.get("total_services", 0) > 0:
                logger.info(f"Tracker already initialized. Day {existing.get('current_day', 1) + existing.get('day_offset', 0)}/{SERIES_LENGTH}")
                return
        except Exception:
            pass

    data = {
        "total_services": len(AWS_SERVICES),
        "completed": [],
        "failed": [],
        "current_day": 1,
        "last_run": None,
        "stats": {
            "total_videos_created": 0,
            "total_uploaded": 0,
            "streak": 0
        }
    }
    _write_progress(data)
    logger.info(f"Tracker initialized with {len(AWS_SERVICES)} services")


def _archive_and_reset() -> Path:
    """
    Archive the finished progress file as logs/progress_<YYYYMMDD>.json
    (with a numeric suffix if that name is taken) and start a new series.
    Returns the archive path.
    """
    date_str = datetime.now().strftime("%Y%m%d")
    archive = PROGRESS_FILE.with_name(f"progress_{date_str}.json")
    n = 2
    while archive.exists():
        archive = PROGRESS_FILE.with_name(f"progress_{date_str}_{n}.json")
        n += 1
    PROGRESS_FILE.rename(archive)
    logger.info(f"Series complete. Archived progress to {archive}; restarting from day 1")
    initialize_tracker()
    return archive


def get_next_service() -> dict:
    """
    Return the next AWS service not yet in the completed list.
    If every service is done, archive the progress file, restart the series
    and return the first service.
    """
    from services.aws_services_list import AWS_SERVICES
    data = _read_progress()
    completed_names = {c["name"] for c in data["completed"]}
    for service in AWS_SERVICES:
        if service["name"] not in completed_names:
            return service
    logger.info(f"All {SERIES_LENGTH} AWS services covered!")
    _archive_and_reset()
    return AWS_SERVICES[0]


def mark_completed(service_name: str, video_path: str, uploaded: bool = False,
                   caption_path: str | None = None) -> None:
    """
    Mark a service's video as created.
    Increments current_day and updates streak. `uploaded` records whether TikTok
    confirmed the upload; only confirmed uploads count towards total_uploaded.
    """
    data = _read_progress()
    today = local_today()
    entry = {
        "name": service_name,
        "video_path": video_path,
        "caption_path": caption_path,
        "day": len(data["completed"]) + 1 + data.get("day_offset", 0),
        "date": today,
        "uploaded": bool(uploaded),
        "completed_at": datetime.now().isoformat()
    }
    if uploaded:
        entry["uploaded_on"] = today
    data["completed"].append(entry)
    data["current_day"] = len(data["completed"]) + 1
    data["last_run"] = datetime.now().isoformat()
    data["stats"]["total_videos_created"] += 1
    if uploaded:
        data["stats"]["total_uploaded"] += 1
        _bump_streak(data["stats"], today)
    _write_progress(data)
    logger.info(
        f"Marked complete: {service_name} | Day {entry['day']}/{SERIES_LENGTH} | "
        f"uploaded={bool(uploaded)}"
    )


def mark_failed(service_name: str, error: str) -> None:
    """
    Mark a service as failed. Day does NOT increment — retries next run.
    The streak is not touched here: it counts published days, and a later
    attempt the same day can still publish.
    """
    data = _read_progress()
    data["failed"].append({
        "name": service_name,
        "error": error[:500],
        "failed_at": datetime.now().isoformat()
    })
    _write_progress(data)
    logger.error(f"Marked failed: {service_name}")


def get_day_number() -> int:
    """
    Day number shown in the video and caption for the next service.
    current_day plus an optional "day_offset" in progress.json, which keeps the
    public numbering going up after entries were removed by hand (a new series
    after a restart starts without an offset).
    """
    data = _read_progress()
    return data.get("current_day", 1) + data.get("day_offset", 0)


def get_stats() -> dict:
    """Return human-readable progress statistics."""
    data = _read_progress()
    done = len(data["completed"])
    total = data["total_services"]
    remaining = total - done
    pct = round((done / total * 100), 1) if total > 0 else 0.0
    est_finish = (
        (datetime.now() + timedelta(days=remaining)).strftime("%Y-%m-%d")
        if done > 0 else "unknown"
    )
    return {
        "done": done,
        "remaining": remaining,
        "total": total,
        "completion_percentage": pct,
        "streak": effective_streak(data["stats"]),
        "estimated_finish_date": est_finish,
        "last_run": data.get("last_run", "never")
    }


def _day_before(iso_date: str) -> str:
    return (datetime.fromisoformat(iso_date).date() - timedelta(days=1)).isoformat()


def _bump_streak(stats: dict, upload_date: str) -> None:
    """
    Streak = consecutive local days with a confirmed upload. Called on each
    confirmed upload: +1 if the previous one was yesterday, unchanged if it was
    already today, otherwise it starts again at 1.
    """
    last = stats.get("last_upload_date")
    if last == upload_date:
        stats["streak"] = max(stats.get("streak", 0), 1)
    elif last == _day_before(upload_date):
        stats["streak"] = stats.get("streak", 0) + 1
    else:
        stats["streak"] = 1
    stats["last_upload_date"] = upload_date


def effective_streak(stats: dict, today: str | None = None) -> int:
    """The stored streak, or 0 if a whole day has passed without a confirmed upload."""
    today = today or local_today()
    last = stats.get("last_upload_date")
    if last in (today, _day_before(today)):
        return stats.get("streak", 0)
    return 0


def default_caption_path(video_path: str) -> str:
    """Caption file written next to the MP4: <name>.mp4 -> <name>_caption.txt."""
    p = Path(video_path)
    return str(p.with_name(f"{p.stem}_caption.txt"))


def uploaded_today() -> dict | None:
    """The completed entry published today (local date), if any."""
    today = local_today()
    for entry in _read_progress()["completed"]:
        if entry.get("uploaded") is True and entry.get("uploaded_on", entry.get("date")) == today:
            return entry
    return None


def pending_upload() -> dict | None:
    """
    The oldest completed entry whose video was created but never published
    (uploaded is explicitly False). Entries from before the field existed are ignored.
    """
    for entry in _read_progress()["completed"]:
        if entry.get("uploaded") is False:
            return entry
    return None


def record_upload(service_name: str, status: str) -> None:
    """
    Record an upload attempt for an existing completed entry (the most recent one
    with this name). status is an uploader UPLOAD_* string; only "published" marks
    the entry uploaded and counts towards total_uploaded.
    """
    data = _read_progress()
    entries = [e for e in data["completed"] if e["name"] == service_name]
    if not entries:
        raise KeyError(f"No completed entry for {service_name}")
    entry = entries[-1]
    entry["upload_status"] = status
    entry["last_upload_attempt"] = datetime.now().isoformat()
    if status == "published" and entry.get("uploaded") is not True:
        entry["uploaded"] = True
        entry["uploaded_on"] = local_today()
        data["stats"]["total_uploaded"] += 1
        _bump_streak(data["stats"], entry["uploaded_on"])
    data["last_run"] = datetime.now().isoformat()
    _write_progress(data)
    logger.info(f"Upload recorded: {service_name} | status={status}")


def requeue(service_name: str) -> None:
    """Drop a completed entry (e.g. its video file is gone) so the service is made again."""
    data = _read_progress()
    before = len(data["completed"])
    data["completed"] = [e for e in data["completed"] if e["name"] != service_name]
    if len(data["completed"]) != before:
        data["current_day"] = len(data["completed"]) + 1
        _write_progress(data)
        logger.warning(f"Re-queued {service_name}: it will be generated again")
