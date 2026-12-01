"""
Central configuration: owner metadata, fonts and series length.

Every module that outputs text imports from here instead of keeping its own copy.
Run the bot from the aws-tiktok-bot/ directory so that `import config` resolves.
"""

from services.aws_services_list import AWS_SERVICES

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
