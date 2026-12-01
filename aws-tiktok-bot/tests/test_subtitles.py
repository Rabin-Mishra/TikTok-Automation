import re

from services.subtitle_generator import generate_subtitles, seconds_to_srt_time

SCRIPT = ("Ever wondered how Netflix serves millions of streams? [pause] Amazon EC2 is the backbone. "
          "You get virtual servers you can launch in seconds. Follow for daily AWS tips.")


def test_seconds_to_srt_time():
    assert seconds_to_srt_time(0) == "00:00:00,000"
    assert seconds_to_srt_time(61.25) == "00:01:01,250"
    assert seconds_to_srt_time(3723.5) == "01:02:03,500"


def test_generate_subtitles(tmp_path):
    path = generate_subtitles(SCRIPT, 40.0, str(tmp_path / "subs.srt"))
    content = open(path, encoding="utf-8").read()
    blocks = [b for b in content.strip().split("\n\n") if b.strip()]
    words = SCRIPT.replace("[pause] ", "").split()
    assert len(blocks) == -(-len(words) // 6)  # 6 words per entry, rounded up
    assert "[PAUSE]" not in content and "[pause]" not in content
    for block in blocks:
        lines = block.split("\n")
        assert lines[0].isdigit()
        assert re.fullmatch(r"\d\d:\d\d:\d\d,\d{3} --> \d\d:\d\d:\d\d,\d{3}", lines[1])
        text = lines[2:]
        assert 1 <= len(text) <= 2
        assert all(t == t.upper() for t in text)
        assert all(len(t.split()) <= 3 for t in text)
    assert blocks[-1].split("\n")[1].endswith("00:00:40,000")


def test_empty_script_raises(tmp_path):
    import pytest
    with pytest.raises(ValueError):
        generate_subtitles("[only a stage direction]", 10.0, str(tmp_path / "x.srt"))
