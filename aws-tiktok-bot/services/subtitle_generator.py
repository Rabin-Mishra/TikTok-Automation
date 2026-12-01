# OWNER METADATA
OWNER_NAME    = "Rabin Mishra"
TIKTOK_HANDLE = "@......rabinnnn"
GITHUB        = "https://github.com/Rabin-Mishra"
PORTFOLIO     = "https://rabinmishra.com.np/"
LINKEDIN      = "https://www.linkedin.com/in/rabin-mishra-3782ba214/"

"""
SRT Subtitle Generator.
Splits script into 6-word chunks, distributes evenly across audio duration.
Subtitles are ALL CAPS, split into 2 lines of 3 words for readability on mobile.
"""

import re, logging
from pathlib import Path

logger = logging.getLogger(__name__)


def seconds_to_srt_time(seconds: float) -> str:
    """
    Convert float seconds to SRT timestamp string HH:MM:SS,mmm.

    Args:
        seconds: Time in seconds (can be float)
    Returns:
        SRT-formatted timestamp string
    """
    hours   = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs    = int(seconds % 60)
    millis  = int((seconds % 1) * 1000)
    return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"


def generate_subtitles(script_text: str, duration: float, output_path: str) -> str:
    """
    Generate a .srt subtitle file from spoken script text.

    Args:
        script_text: Full spoken script (stage directions in [brackets] are removed)
        duration: Audio duration in seconds
        output_path: Where to save the .srt file
    Returns:
        output_path (str)
    """
    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    # Clean: remove [stage directions], collapse whitespace
    cleaned = re.sub(r'\[.*?\]', '', script_text)
    cleaned = re.sub(r'\s+', ' ', cleaned).strip()

    words = cleaned.split()
    if not words:
        raise ValueError("Script text is empty after cleaning")

    chunk_size = 6
    chunks = [words[i:i+chunk_size] for i in range(0, len(words), chunk_size)]
    time_per_chunk = duration / len(chunks)

    srt_lines = []
    for i, chunk in enumerate(chunks):
        start = i * time_per_chunk
        end   = (i + 1) * time_per_chunk

        # Format as 2 lines of max 3 words each, ALL CAPS
        upper_words = [w.upper() for w in chunk]
        if len(upper_words) > 3:
            line1 = " ".join(upper_words[:3])
            line2 = " ".join(upper_words[3:])
            display = f"{line1}\n{line2}"
        else:
            display = " ".join(upper_words)

        srt_lines.extend([
            str(i + 1),
            f"{seconds_to_srt_time(start)} --> {seconds_to_srt_time(end)}",
            display,
            ""  # blank line separator required by SRT spec
        ])

    Path(output_path).write_text("\n".join(srt_lines), encoding="utf-8")

    # Verify
    if not Path(output_path).exists():
        raise RuntimeError(f"Subtitle file not created: {output_path}")

    logger.info(f"Subtitles: {output_path} | {len(chunks)} entries | {duration:.1f}s audio")
    return output_path
