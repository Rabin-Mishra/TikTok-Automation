"""
Push notifications via ntfy.sh.

Sends a POST to https://ntfy.sh/<NTFY_TOPIC>. If NTFY_TOPIC is empty, nothing is sent.
Install the ntfy app on your phone and subscribe to the same topic name.
Notifications must never break the pipeline: every error is caught and logged.
"""

import logging
import os

import requests
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

NTFY_SERVER = "https://ntfy.sh"
PRIORITIES = {"min": 1, "low": 2, "default": 3, "high": 4, "urgent": 5}

SESSION_REFRESH_STEPS = (
    "The TikTok sessionid cookie has expired. To fix it:\n"
    "1. Open tiktok.com in your browser and make sure you are logged in.\n"
    "2. Press F12 -> Storage (Firefox) or Application (Chrome) -> Cookies -> "
    "https://www.tiktok.com -> row 'sessionid' -> copy the Value.\n"
    "3. Paste it into aws-tiktok-bot/.env as TIKTOK_SESSION_ID=<value> and save.\n"
    "Nothing else to do: the next scheduled attempt retries the upload."
)


def _ascii(text: str) -> str:
    """HTTP headers must be latin-1; keep titles plain ASCII (emoji go in tags)."""
    return text.encode("ascii", "ignore").decode().strip()


def notify(title: str, message: str, priority: str = "default", tags=()) -> bool:
    """
    Send one notification. Returns True if ntfy accepted it, False otherwise
    (including when NTFY_TOPIC is not set). Never raises.
    """
    try:
        topic = os.getenv("NTFY_TOPIC", "").strip()
        if not topic:
            return False
        headers = {
            "Title": _ascii(title),
            "Priority": str(PRIORITIES.get(priority, priority)),
        }
        if tags:
            headers["Tags"] = ",".join(tags)
        response = requests.post(
            f"{NTFY_SERVER}/{topic}",
            data=message.encode("utf-8"),
            headers=headers,
            timeout=10,
        )
        response.raise_for_status()
        logger.info(f"Notification sent: {title}")
        return True
    except Exception as e:
        logger.warning(f"Notification failed ({title}): {e}")
        return False


def notify_published(service_name: str, day) -> bool:
    return notify(f"Published: Day {day} - {service_name}",
                  f"{service_name} (day {day}) is live on TikTok.",
                  priority="low", tags=("white_check_mark",))


def notify_upload_failed(service_name: str, day, status: str) -> bool:
    return notify(f"Upload failed: {service_name}",
                  f"The video for {service_name} (day {day}) was created but not published "
                  f"(status: {status}). The next scheduled attempt retries the upload. "
                  f"Details: logs/pipeline.log and screenshots in logs/.",
                  priority="high", tags=("warning",))


def notify_unconfirmed(service_name: str) -> bool:
    return notify(f"Check TikTok: {service_name}",
                  f"Post was clicked for {service_name} but TikTok did not confirm it, so the bot "
                  "will not retry by itself (it could post twice). Check your TikTok profile:\n"
                  "- if it is live: python main.py --mark-published\n"
                  "- if not: python main.py --once --force\n"
                  "(run in aws-tiktok-bot/ with the .venv python)",
                  priority="high", tags=("warning",))


def notify_pipeline_error(service_name: str, error) -> bool:
    first_line = (str(error).strip().splitlines() or ["(no message)"])[0][:300]
    return notify(f"Pipeline error: {service_name}",
                  f"{first_line}\nThe next scheduled attempt retries. Full details: logs/pipeline.log",
                  priority="high", tags=("rotating_light",))


def notify_session_expired() -> bool:
    return notify("TikTok session expired - action needed", SESSION_REFRESH_STEPS,
                  priority="urgent", tags=("key", "rotating_light"))
