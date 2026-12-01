"""
Central configuration: owner metadata, fonts and series length.

Every module that outputs text imports from here instead of keeping its own copy.
Run the bot from the aws-tiktok-bot/ directory so that `import config` resolves.
"""

import logging
import os

from dotenv import load_dotenv

from services.aws_services_list import AWS_SERVICES

load_dotenv()
_log = logging.getLogger(__name__)

# ---- Owner metadata ----
OWNER_NAME    = "Rabin Mishra"
TIKTOK_HANDLE = "@......rabinnnn"
GITHUB        = "https://github.com/Rabin-Mishra"
PORTFOLIO     = "https://rabinmishra.com.np/"
LINKEDIN      = "https://www.linkedin.com/in/er-rabin-mishra-3782ba214/"

TIKTOK_PROFILE_URL = f"https://www.tiktok.com/{TIKTOK_HANDLE}"


def short_url(url: str) -> str:
    """Display form of a URL: no scheme, no 'www.', no trailing slash."""
    return url.split("://", 1)[-1].removeprefix("www.").rstrip("/")


GITHUB_SHORT    = short_url(GITHUB)      # github.com/Rabin-Mishra
PORTFOLIO_SHORT = short_url(PORTFOLIO)   # rabinmishra.com.np
LINKEDIN_SHORT  = short_url(LINKEDIN)    # linkedin.com/in/er-rabin-mishra-3782ba214

# ---- Fonts (fonts-liberation package on Ubuntu/Debian) ----
FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_REG  = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

# ---- Series ----
# One video per catalogue entry, so the series is as long as the catalogue.
SERIES_LENGTH = len(AWS_SERVICES)

# ---- Runtime settings from .env ----
TIMEZONE = os.getenv("TIMEZONE", "").strip() or "Asia/Kathmandu"

# Browser used for the TikTok upload. Headless Chromium crashes on TikTok
# Studio ("Target crashed"), so the default is a visible browser; under
# systemd it runs inside xvfb-run, so nothing appears on the desktop.
ALLOWED_BROWSER_CHANNELS = {"", "chrome"}


def parse_bool(value: str | None, default: bool) -> bool:
    """Parse a true/false setting from .env; unknown or empty values give `default`."""
    if value is None or not value.strip():
        return default
    v = value.strip().lower()
    if v in {"1", "true", "yes", "on"}:
        return True
    if v in {"0", "false", "no", "off"}:
        return False
    _log.warning(f"Unrecognised boolean value {value!r}; using {default}")
    return default


def browser_settings(env=os.environ) -> tuple[bool, str | None]:
    """
    (headless, channel) for Playwright from TIKTOK_HEADLESS / TIKTOK_BROWSER_CHANNEL.
    channel None means Playwright's bundled Chromium; "chrome" means installed Google Chrome.
    """
    headless = parse_bool(env.get("TIKTOK_HEADLESS"), False)
    channel = (env.get("TIKTOK_BROWSER_CHANNEL") or "").strip().lower()
    if channel not in ALLOWED_BROWSER_CHANNELS:
        _log.warning(
            f"TIKTOK_BROWSER_CHANNEL={channel!r} is not supported "
            f"(use empty or 'chrome'); falling back to Playwright Chromium"
        )
        channel = ""
    return headless, (channel or None)


TIKTOK_HEADLESS, TIKTOK_BROWSER_CHANNEL = browser_settings()
