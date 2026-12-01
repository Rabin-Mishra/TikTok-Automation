# OWNER METADATA
OWNER_NAME    = "Rabin Mishra"
TIKTOK_HANDLE = "@......rabinnnn"
GITHUB        = "https://github.com/Rabin-Mishra"
PORTFOLIO     = "https://rabinmishra.com.np/"
LINKEDIN      = "https://www.linkedin.com/in/rabin-mishra-3782ba214/"

"""
Video Composer — FFmpeg orchestrator.
Builds 1080x1920 TikTok-compatible MP4 with:
  - Gradient background
  - Animated text overlays (AWS label, service name, key points with fade-in)
  - Owner credits (always visible at bottom)
  - ElevenLabs voiceover audio
  - Burned-in SRT subtitles (hardcoded so TikTok always shows them)
  - Optional background music at 10% volume
"""

import subprocess, logging, json, textwrap, requests
from pathlib import Path

logger = logging.getLogger(__name__)

# Verified font paths on this Ubuntu install
FONT_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
FONT_REG  = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"

# Color hex strings for FFmpeg drawtext (no # prefix)
C_ORANGE   = "FF9900"   # AWS orange
C_WHITE    = "FFFFFF"
C_GRAY     = "CCCCCC"
C_BLUE     = "88CCFF"   # portfolio link
C_DIM      = "AAAAAA"   # github/linkedin


class VideoCompositionError(Exception):
    """Raised when FFmpeg fails or output file is invalid."""
    pass


def _ffmpeg_escape(text: str) -> str:
    """
    Escape special characters for FFmpeg drawtext filter.
    FFmpeg drawtext is sensitive to: \\ ' : [ ] ,
    """
    return (str(text)
        .replace("\\", "\\\\")
        .replace("'",  "\\'")
        .replace(":",  "\\:")
        .replace("[",  "\\[")
        .replace("]",  "\\]")
        .replace(",",  "\\,")
        .replace("%",  "\\%")
    )


def _get_audio_duration(audio_path: str) -> float:
    """Get exact audio duration via ffprobe."""
    result = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", audio_path],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        raise VideoCompositionError(f"ffprobe failed on {audio_path}: {result.stderr}")
    return float(json.loads(result.stdout)["format"]["duration"])


def compose_video(
    service: dict,
    script_data: dict,
    audio_path: str,
    subtitle_path: str,
    background_path: str,
    output_path: str,
    day_number: int
) -> str:
    """
    Compose final TikTok MP4 using FFmpeg.

    Args:
        service:         AWS service dict (name, full_name, category)
        script_data:     Script dict from Gemini (title, script, key_points)
        audio_path:      Path to ElevenLabs MP3
        subtitle_path:   Path to .srt file
        background_path: Path to 1080x1920 background PNG
        output_path:     Where to save the final MP4
        day_number:      Day number in the 365-day series
    Returns:
        output_path (str)
    Raises:
        VideoCompositionError: if FFmpeg fails or output is too small
    """
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    audio_duration = _get_audio_duration(audio_path)
    video_duration = audio_duration + 2.0  # 2s buffer at end

    # Escape all text strings for FFmpeg
    svc_name  = _ffmpeg_escape(service["name"])
    svc_full  = _ffmpeg_escape(service["full_name"])
    svc_cat   = _ffmpeg_escape(service.get("category", "AWS"))
    kp_raw    = script_data.get("key_points", [])
    day_str   = _ffmpeg_escape(f"Day {day_number}/365")

    # Subtitle path must be absolute; escape colons and spaces for FFmpeg on Linux
    sub_abs = str(Path(subtitle_path).resolve())
    sub_esc = sub_abs.replace("\\", "/").replace(":", "\\:").replace(" ", "\\ ")

    # Check for optional background music
    music_path = Path("assets/music/background.mp3")
    has_music  = music_path.exists()

    # Load icon mapping and download if cached icon is missing
    icon_map = {}
    icon_map_path = Path("services/aws_icons_map.json")
    if icon_map_path.exists():
        try:
            icon_map = json.loads(icon_map_path.read_text(encoding="utf-8"))
        except Exception as e:
            logger.warning(f"Failed to load aws_icons_map.json: {e}")

    icon_url = icon_map.get(service["name"])
    icon_local_path = None
    if icon_url:
        icon_dir = Path("assets/icons")
        icon_dir.mkdir(parents=True, exist_ok=True)
        icon_local_path = icon_dir / f"{service['name']}.png"
        if not icon_local_path.exists():
            logger.info(f"Downloading service icon from {icon_url}...")
            try:
                r = requests.get(icon_url, timeout=15)
                if r.status_code == 200:
                    icon_local_path.write_bytes(r.content)
                    logger.info(f"Downloaded icon for {service['name']}")
                else:
                    logger.warning(f"Icon download status code: {r.status_code}")
                    icon_local_path = None
            except Exception as e:
                logger.warning(f"Failed to download icon for {service['name']}: {e}")
                icon_local_path = None

    has_logo = icon_local_path is not None and icon_local_path.exists()

    # ============================================================
    # FILTER COMPLEX — built section by section, joined with ;
    # ============================================================
    f = []  # filter parts list

    # 1. Scale background image to exact TikTok resolution
    f.append("[0:v]scale=1080:1920,setsar=1[bg]")

    # 2. Scale logo input and fade in at t=0.5
    if has_logo:
        logo_idx = 3 if has_music else 2
        f.append(f"[{logo_idx}:v]scale=140:140[logo_scaled]")
        f.append(f"[logo_scaled]fade=in:st=0.5:d=1.0:alpha=1[logo_faded]")

    # 3. AWS label — top left, AWS orange, small
    f.append(
        f"[bg]drawtext="
        f"fontfile='{FONT_BOLD}':"
        f"text='AWS':"
        f"fontsize=32:"
        f"fontcolor={C_ORANGE}:"
        f"x=54:y=120[v1]"
    )

    # 4. Overlay logo on background (if present)
    if has_logo:
        f.append(f"[v1][logo_faded]overlay=x=(W-140)/2:y=60[v_logo]")
        logo_out = "v_logo"
    else:
        logo_out = "v1"

    # 5. Service name — centered, slides down from y=200 to y=250 while fading in
    f.append(
        f"[{logo_out}]drawtext="
        f"fontfile='{FONT_BOLD}':"
        f"text='{svc_name}':"
        f"fontsize=80:"
        f"fontcolor={C_WHITE}:"
        f"x=(w-text_w)/2:y='if(lt(t,0.5),200,if(lt(t,1.5),200+50*(t-0.5),250))':"
        f"alpha='if(lt(t,0.5),0,if(lt(t,1.5),(t-0.5)/1,1))'[v2]"
    )

    # 6. Full service name — smaller subtitle below service name
    f.append(
        f"[v2]drawtext="
        f"fontfile='{FONT_REG}':"
        f"text='{svc_full}':"
        f"fontsize=32:"
        f"fontcolor={C_GRAY}:"
        f"x=(w-text_w)/2:y=350[v3]"
    )

    # 7. Category label — left-aligned, AWS orange
    f.append(
        f"[v3]drawtext="
        f"fontfile='{FONT_BOLD}':"
        f"text='▸ {svc_cat}':"
        f"fontsize=28:"
        f"fontcolor={C_ORANGE}:"
        f"x=54:y=420[v4]"
    )

    # 8. Orange divider bar under category
    f.append(
        f"[v4]drawbox="
        f"x=54:y=470:w=200:h=3:"
        f"color={C_ORANGE}@1.0:t=fill[v5]"
    )

    # 9. Key points — staggered wrapped multi-line text with slide-in from left (x=30 to x=80)
    start_y = 540
    spacing = 50
    current = "v5"
    kp_starts = [8, 18, 28, 38]

    for i, (kp_text, t_start) in enumerate(zip(kp_raw[:4], kp_starts)):
        # Wrap text nicely for mobile screen limits
        wrapped_lines = textwrap.wrap(kp_text, width=42, initial_indent="▸ ", subsequent_indent="  ")
        wrapped_text = "\n".join(wrapped_lines)
        escaped_text = _ffmpeg_escape(wrapped_text)
        
        nxt = f"v_kp_{i}"
        fade = f"if(lt(t,{t_start}),0,if(lt(t,{t_start}+1),(t-{t_start})/1,1))"
        slide_x = f"if(lt(t,{t_start}),30,if(lt(t,{t_start}+1),30+50*(t-{t_start}),80))"
        
        f.append(
            f"[{current}]drawtext="
            f"fontfile='{FONT_BOLD}':"
            f"text='{escaped_text}':"
            f"fontsize=32:"
            f"fontcolor={C_WHITE}:"
            f"x='{slide_x}':y={start_y}:"
            f"line_spacing=8:"
            f"alpha='{fade}'[{nxt}]"
        )
        current = nxt
        # Increment y position based on number of wrapped lines rendered
        start_y += len(wrapped_lines) * (32 + 8) + spacing

    # 10. Day counter — bottom section, always visible
    f.append(
        f"[{current}]drawtext="
        f"fontfile='{FONT_BOLD}':"
        f"text='{day_str}':"
        f"fontsize=28:"
        f"fontcolor={C_ORANGE}:"
        f"x=54:y=1680[va]"
    )

    # 11. Owner name
    f.append(
        f"[va]drawtext="
        f"fontfile='{FONT_BOLD}':"
        f"text='Rabin Mishra':"
        f"fontsize=32:"
        f"fontcolor={C_WHITE}:"
        f"x=54:y=1740[vb]"
    )

    # 12. Portfolio URL
    f.append(
        f"[vb]drawtext="
        f"fontfile='{FONT_REG}':"
        f"text='rabinmishra.com.np':"
        f"fontsize=26:"
        f"fontcolor={C_BLUE}:"
        f"x=54:y=1790[vc]"
    )

    # 13. GitHub + LinkedIn (smaller, dimmed)
    social_text = _ffmpeg_escape("github.com/Rabin-Mishra  |  linkedin.com/in/rabin-mishra-3782ba214/")
    f.append(
        f"[vc]drawtext="
        f"fontfile='{FONT_REG}':"
        f"text='{social_text}':"
        f"fontsize=20:"
        f"fontcolor={C_DIM}:"
        f"x=54:y=1845[vd]"
    )

    # 14. Burned-in subtitles — smaller font, aligned bottom center, relative to 1080x1920
    subtitle_style = (
        "FontName=Liberation Sans,"
        "FontSize=44,"
        "PrimaryColour=&HFFFFFF,"
        "OutlineColour=&H000000,"
        "Outline=2.5,"
        "Shadow=0,"
        "Alignment=2,"
        "MarginV=120,"
        "PlayResX=1080,"
        "PlayResY=1920"
    )
    f.append(
        f"[vd]subtitles='{sub_esc}':"
        f"force_style='{subtitle_style}'[video_out]"
    )

    # 15. Audio: mix voiceover + optional background music
    if has_music:
        f.append("[1:a][2:a]amix=inputs=2:weights=1 0.1:duration=first[audio_out]")

    filter_complex = ";\n".join(f)

    # ============================================================
    # BUILD FFMPEG COMMAND
    # ============================================================
    cmd = [
        "ffmpeg", "-y",
        "-loop", "1", "-i", str(background_path),
        "-i", str(audio_path),
    ]
    if has_music:
        cmd += ["-i", str(music_path)]
    if has_logo:
        cmd += ["-loop", "1", "-i", str(icon_local_path)]

    cmd += [
        "-filter_complex", filter_complex,
        "-map", "[video_out]",
        "-map", "[audio_out]" if has_music else "1:a",
        "-c:v",    "libx264",
        "-preset", "fast",
        "-crf",    "23",
        "-c:a",    "aac",
        "-b:a",    "192k",
        "-ar",     "44100",
        "-t",      str(video_duration),
        "-pix_fmt","yuv420p",
        str(output_path)
    ]

    logger.debug(f"FFmpeg command:\n{' '.join(cmd)}")
    logger.debug(f"Filter complex:\n{filter_complex}")

    result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)

    # Always log FFmpeg stderr at DEBUG level (essential for troubleshooting)
    if result.stderr:
        logger.debug(f"FFmpeg stderr:\n{result.stderr}")

    if result.returncode != 0:
        # Log last 3000 chars of stderr (most useful part is at the end)
        logger.error(f"FFmpeg FAILED (code {result.returncode}):\n{result.stderr[-3000:]}")
        raise VideoCompositionError(
            f"FFmpeg returned code {result.returncode}. "
            f"Check logs/pipeline.log for full stderr."
        )

    out = Path(output_path)
    if not out.exists() or out.stat().st_size < 1_000_000:
        raise VideoCompositionError(
            f"Output file missing or suspiciously small (<1MB): {output_path}"
        )

    size_mb = out.stat().st_size / 1_000_000
    logger.info(f"Video composed: {output_path} | {size_mb:.1f}MB | {video_duration:.1f}s")
    return str(output_path)
