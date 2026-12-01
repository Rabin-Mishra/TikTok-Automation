"""Every character drawn on screen must exist in the font (no empty boxes)."""
import pytest

import config
from services.aws_services_list import AWS_SERVICES
from services.video_composer import BULLET

ttLib = pytest.importorskip("fontTools.ttLib")


def _cmap(path):
    return ttLib.TTFont(path).getBestCmap()


def _missing(texts, cmap):
    return sorted({c for t in texts for c in t if c != "\n" and ord(c) not in cmap})


def test_bullet_exists_and_old_triangle_does_not():
    bold = _cmap(config.FONT_BOLD)
    assert ord(BULLET) in bold
    assert 0x25B8 not in bold  # ▸ — the reason the bullet was changed


def test_all_on_screen_text_has_glyphs():
    bold_texts = ["AWS", config.OWNER_NAME, f"{BULLET} ",
                  f"Day {config.SERIES_LENGTH}/{config.SERIES_LENGTH}", "0123456789"]
    reg_texts = [config.PORTFOLIO_SHORT, f"{config.GITHUB_SHORT}  |  {config.LINKEDIN_SHORT}"]
    for s in AWS_SERVICES:
        # name: title + watermark; category: label + badge (upper case)
        bold_texts += [s["name"], f"{BULLET} {s['category']}", s["category"].upper()]
        reg_texts.append(s["full_name"])
    assert _missing(bold_texts, _cmap(config.FONT_BOLD)) == []
    assert _missing(reg_texts, _cmap(config.FONT_REG)) == []
