# OWNER METADATA
OWNER_NAME    = "Rabin Mishra"
TIKTOK_HANDLE = "@......rabinnnn"
GITHUB        = "https://github.com/Rabin-Mishra"
PORTFOLIO     = "https://rabinmishra.com.np/"
LINKEDIN      = "https://www.linkedin.com/in/rabin-mishra-3782ba214/"

"""
Voiceover Generator — ElevenLabs TTS (Adam voice) → MP3.
Returns (file_path, duration_in_seconds).
"""

import os, subprocess, json, logging
from pathlib import Path
from dotenv import load_dotenv
from elevenlabs.client import ElevenLabs
from elevenlabs import VoiceSettings

load_dotenv()
logger = logging.getLogger(__name__)

ADAM_VOICE_ID = "pNInz6obpgDQGcFmaJgB"


def _get_audio_duration(file_path: str) -> float:
    """
    Use ffprobe to get the exact duration of an audio file.

    Args:
        file_path: Path to MP3 or any audio file
    Returns:
        Duration in seconds as float
    Raises:
        RuntimeError: if ffprobe fails
    """
    result = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", file_path],
        capture_output=True, text=True
    )
    if result.returncode != 0:
        raise RuntimeError(f"ffprobe failed: {result.stderr}")
    data = json.loads(result.stdout)
    return float(data["format"]["duration"])


def generate_voiceover(script_text: str, output_path: str) -> tuple[str, float]:
    """
    Convert script text to MP3 using ElevenLabs Adam voice.

    Args:
        script_text: Spoken script (130-145 words)
        output_path: Where to save the MP3 file
    Returns:
        Tuple of (output_path, duration_in_seconds)
    Raises:
        EnvironmentError: if ELEVENLABS_API_KEY not set
        RuntimeError: if file is empty after saving
    """
    api_key = os.getenv("ELEVENLABS_API_KEY")
    if not api_key or "your_" in api_key:
        raise EnvironmentError(
            "ELEVENLABS_API_KEY not set in .env. "
            "Get yours at: https://elevenlabs.io/app/settings/api-keys"
        )

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)

    client = ElevenLabs(api_key=api_key)

    audio = client.text_to_speech.convert(
        voice_id=ADAM_VOICE_ID,
        text=script_text,
        model_id="eleven_multilingual_v2",
        voice_settings=VoiceSettings(
            stability=0.5,
            similarity_boost=0.8,
            style=0.2,
            use_speaker_boost=True
        )
    )

    with open(output_path, "wb") as f:
        for chunk in audio:
            f.write(chunk)

    # Verify file was actually written and is not empty
    out = Path(output_path)
    if not out.exists() or out.stat().st_size == 0:
        raise RuntimeError(f"Voiceover file missing or empty after save: {output_path}")

    duration = _get_audio_duration(output_path)
    logger.info(f"Voiceover: {output_path} | {duration:.1f}s | {out.stat().st_size/1024:.0f}KB")
    return output_path, duration
