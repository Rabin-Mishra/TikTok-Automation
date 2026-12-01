"""
Tests that call paid APIs (Gemini, ElevenLabs).

Skipped unless the API key is set AND RUN_API_TESTS=1, so a plain `pytest`
with a filled-in .env never spends quota by accident.
"""
import os
from pathlib import Path

import pytest
from dotenv import load_dotenv

import config

load_dotenv()
RUN_API = os.getenv("RUN_API_TESTS") == "1"

needs_gemini = pytest.mark.skipif(
    not (RUN_API and os.getenv("GOOGLE_AI_API_KEY")),
    reason="set GOOGLE_AI_API_KEY and RUN_API_TESTS=1 to call Gemini",
)
needs_elevenlabs = pytest.mark.skipif(
    not (RUN_API and os.getenv("ELEVENLABS_API_KEY")),
    reason="set ELEVENLABS_API_KEY and RUN_API_TESTS=1 to call ElevenLabs",
)


@needs_gemini
def test_script_generator(sample_service):
    from services.script_generator import generate_script
    result = generate_script(sample_service)
    wc = len(result["script"].split())
    assert 110 <= wc <= 165, wc
    assert len(result["key_points"]) == 5
    assert "{DAY_NUMBER}" in result["caption"]
    assert config.OWNER_NAME in result["caption"]
    assert config.PORTFOLIO_SHORT in result["caption"]


@needs_elevenlabs
def test_voiceover(tmp_path):
    from services.voiceover import generate_voiceover
    path, duration = generate_voiceover("Amazon EC2 gives you virtual servers in the cloud.",
                                        str(tmp_path / "voice.mp3"))
    assert Path(path).stat().st_size > 0
    assert duration > 0
