from PIL import ImageFont

import config
from services.video_composer import (
    KP_BOTTOM, KP_MAX_W, KP_TOP, TITLE_MAX_W,
    _ffmpeg_escape, _fit_font_size, _layout_key_points,
)
from services.aws_services_list import AWS_SERVICES


def test_ffmpeg_escape_special_characters():
    assert _ffmpeg_escape("a:b") == "a\\:b"
    assert _ffmpeg_escape("it's") == "it\\'s"
    assert _ffmpeg_escape("[x],y") == "\\[x\\]\\,y"
    assert _ffmpeg_escape("100%") == "100\\%"
    assert _ffmpeg_escape("back\\slash") == "back\\\\slash"
    # backslash is escaped first, so the escapes added later are not doubled
    assert _ffmpeg_escape("\\:") == "\\\\\\:"


def test_titles_fit_in_safe_width():
    bold = config.FONT_BOLD
    for s in AWS_SERVICES:
        size = _fit_font_size(s["name"], bold, 80, TITLE_MAX_W)
        assert ImageFont.truetype(bold, size).getlength(s["name"]) <= TITLE_MAX_W, s["name"]


def test_key_points_fit_above_subtitles():
    long_kp = ["A deliberately long key point that keeps going and going to make sure the layout "
               "shrinks the font instead of running into the subtitles underneath it."] * 4
    for kps in (["Short point"] * 4, long_kp):
        size, wrapped = _layout_key_points(kps)
        font = ImageFont.truetype(config.FONT_BOLD, size)
        line_h, gap = size + 8, (50 if size >= 30 else 36)
        total = sum(len(w) * line_h for w in wrapped) + gap * (len(wrapped) - 1)
        assert KP_TOP + total <= KP_BOTTOM
        assert all(font.getlength(line) <= KP_MAX_W for w in wrapped for line in w)
