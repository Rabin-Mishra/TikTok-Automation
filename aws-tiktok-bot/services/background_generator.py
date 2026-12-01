"""
Background Generator — creates 1080x1920 gradient PNG per AWS service category.
Each category has a unique color scheme so viewers can visually identify content type.
"""

import logging
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

from config import FONT_BOLD

logger = logging.getLogger(__name__)

AWS_ORANGE = (255, 153, 0)

# Category color schemes: (top_rgb, bottom_rgb, accent_rgb)
CATEGORY_COLORS = {
    "Compute":        {"top": (13, 27, 42),   "bottom": (27, 79, 114),  "accent": (41, 182, 246)},
    "Storage":        {"top": (20, 33, 61),   "bottom": (60, 9, 108),   "accent": (179, 58, 240)},
    "Database":       {"top": (11, 37, 69),   "bottom": (17, 100, 68),  "accent": (52, 211, 153)},
    "Networking":     {"top": (27, 20, 53),   "bottom": (74, 20, 140),  "accent": (129, 90, 213)},
    "Security":       {"top": (42, 9, 9),     "bottom": (109, 40, 40),  "accent": (239, 68, 68)},
    "ML/AI":          {"top": (10, 10, 42),   "bottom": (30, 27, 75),   "accent": (99, 102, 241)},
    "Analytics":      {"top": (5, 32, 44),    "bottom": (14, 93, 120),  "accent": (34, 211, 238)},
    "DevOps":         {"top": (20, 27, 11),   "bottom": (54, 83, 20),   "accent": (163, 230, 53)},
    "Serverless":     {"top": (42, 20, 0),    "bottom": (120, 60, 10),  "accent": (251, 146, 60)},
    "Containers":     {"top": (0, 30, 42),    "bottom": (0, 80, 110),   "accent": (56, 189, 248)},
    "IoT":            {"top": (10, 40, 20),   "bottom": (20, 100, 50),  "accent": (74, 222, 128)},
    "Migration":      {"top": (30, 30, 10),   "bottom": (80, 70, 20),   "accent": (234, 179, 8)},
    "Cost Management":{"top": (20, 40, 10),   "bottom": (50, 100, 30),  "accent": (132, 204, 22)},
    "Management":     {"top": (30, 10, 40),   "bottom": (80, 30, 100),  "accent": (192, 132, 252)},
    "default":        {"top": (13, 27, 42),   "bottom": (27, 42, 60),   "accent": (255, 153, 0)},
}

W, H = 1080, 1920

# Layout, matching video_composer.py: key points end by y=1320, subtitles end at
# y≈1450, credits start at y=1680, and the right-most 120 px stay free for
# TikTok's buttons. The decorative watermark sits in the gap between the
# subtitles and the credits so it never runs into text.
SAFE_RIGHT   = 120
WM_TOP       = 1475
WM_BOTTOM    = 1650


def generate_background(service: dict, output_path: str) -> str:
    """
    Generate a 1080x1920 gradient PNG background for an AWS service video.

    Args:
        service: dict with at minimum 'name' and 'category' keys
        output_path: Where to save the PNG file
    Returns:
        output_path (str)
    """
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    colors = CATEGORY_COLORS.get(service.get("category", "default"), CATEGORY_COLORS["default"])

    img  = Image.new("RGB", (W, H))
    draw = ImageDraw.Draw(img)

    # --- Vertical gradient ---
    tr, tg, tb = colors["top"]
    br, bg_, bb = colors["bottom"]
    for y in range(H):
        t = y / H
        r = int(tr + (br - tr) * t)
        g = int(tg + (bg_ - tg) * t)
        b = int(tb + (bb - tb) * t)
        draw.line([(0, y), (W, y)], fill=(r, g, b))

    # --- AWS orange accent bar at very top (6px) ---
    draw.rectangle([(0, 0), (W, 6)], fill=AWS_ORANGE)

    # --- Subtle tech grid lines ---
    gc = tuple(min(255, c + 18) for c in colors["top"])
    for x in range(0, W, 80):
        draw.line([(x, 0), (x, H)], fill=gc, width=1)
    for y in range(0, H, 80):
        draw.line([(0, y), (W, y)], fill=gc, width=1)

    # --- Large faded watermark of service name (very subtle) ---
    # Between the subtitles and the credits, centred inside the safe width.
    try:
        wm_color = tuple(min(255, c + 30) for c in colors["bottom"])
        max_w    = W - 2 * SAFE_RIGHT
        size     = 160
        while True:
            wm_font = ImageFont.truetype(FONT_BOLD, size)
            bbox    = draw.textbbox((0, 0), service["name"], font=wm_font)
            wm_w, wm_h = bbox[2] - bbox[0], bbox[3] - bbox[1]
            if (wm_w <= max_w and wm_h <= WM_BOTTOM - WM_TOP) or size <= 40:
                break
            size -= 8
        x = (W - wm_w) // 2 - bbox[0]
        y = WM_TOP + (WM_BOTTOM - WM_TOP - wm_h) // 2 - bbox[1]
        draw.text((x, y), service["name"], font=wm_font, fill=wm_color)
    except Exception:
        pass  # watermark is decorative — skip if font issue

    # --- Category badge (top-right pill, inside the safe area) ---
    try:
        badge_font = ImageFont.truetype(FONT_BOLD, 26)
        cat_text   = service.get("category", "AWS").upper()
        bb         = draw.textbbox((0, 0), cat_text, font=badge_font)
        bw, bh     = bb[2] - bb[0] + 30, bb[3] - bb[1] + 16
        bx, by     = W - SAFE_RIGHT - 1 - bw, 60   # right edge (inclusive) at x=959
        draw.rounded_rectangle([(bx, by), (bx + bw, by + bh)], radius=10, fill=colors["accent"])
        draw.text((bx + 15, by + 8), cat_text, font=badge_font, fill=(0, 0, 0))
    except Exception:
        pass

    img.save(output_path, "PNG")

    size_kb = Path(output_path).stat().st_size / 1024
    logger.info(f"Background: {output_path} | {size_kb:.0f}KB | {service['name']} ({service.get('category','')})")
    return output_path
