# OWNER METADATA
OWNER_NAME    = "Rabin Mishra"
TIKTOK_HANDLE = "@......rabinnnn"
GITHUB        = "https://github.com/Rabin-Mishra"
PORTFOLIO     = "https://rabinmishra.com.np/"
LINKEDIN      = "https://www.linkedin.com/in/rabin-mishra-3782ba214/"

"""
Independent module tests. Run BEFORE wiring everything into main.py.
Tests each module in isolation so failures are easy to locate.
Usage: python3 test_pipeline.py
"""

import os, sys
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()

TEST_SERVICE = {
    "id": 1, "name": "EC2", "full_name": "Amazon Elastic Compute Cloud",
    "category": "Compute", "difficulty": "beginner",
    "description": "Virtual servers in the cloud",
    "use_cases": ["web hosting", "batch processing", "HPC"],
    "related_services": ["EBS", "VPC", "Auto Scaling"]
}

def test_aws_services_list():
    from services.aws_services_list import AWS_SERVICES
    assert len(AWS_SERVICES) >= 365, f"Need 365+, got {len(AWS_SERVICES)}"
    required = {"id","name","full_name","category","difficulty","description","use_cases","related_services"}
    for s in AWS_SERVICES:
        missing = required - set(s.keys())
        assert not missing, f"Missing keys {missing} in service: {s.get('name','?')}"
    from collections import Counter
    cats = Counter(s["category"] for s in AWS_SERVICES)
    print(f"  Categories: {dict(cats)}")
    print(f"✅ aws_services_list: {len(AWS_SERVICES)} services")

def test_tracker():
    from services.tracker import initialize_tracker, get_next_service, get_stats, get_day_number
    initialize_tracker()
    svc   = get_next_service()
    stats = get_stats()
    day   = get_day_number()
    assert svc is not None
    assert "done" in stats and "remaining" in stats
    print(f"  Next: {svc['name']} | Day: {day} | Stats: {stats}")
    print(f"✅ tracker OK")

def test_script_generator():
    if not os.getenv("GOOGLE_AI_API_KEY"):
        print("⏭️  script_generator: SKIPPED (set GOOGLE_AI_API_KEY in .env)")
        return
    from services.script_generator import generate_script
    result = generate_script(TEST_SERVICE)
    wc = len(result["script"].split())
    assert 110 <= wc <= 165, f"Word count out of range: {wc}"
    assert len(result["key_points"]) == 5
    assert "{DAY_NUMBER}" in result["caption"], "caption missing {{DAY_NUMBER}} placeholder"
    assert "Rabin Mishra" in result["caption"]
    assert "rabinmishra.com.np" in result["caption"]
    print(f"  Words: {wc} | Title: {result['title']}")
    print(f"✅ script_generator OK")

def test_voiceover():
    if not os.getenv("ELEVENLABS_API_KEY"):
        print("⏭️  voiceover: SKIPPED (set ELEVENLABS_API_KEY in .env)")
        return
    from services.voiceover import generate_voiceover
    # Repeated to make video duration long enough (>30 seconds) to exceed the 1MB size threshold
    test_text = "Amazon EC2 gives you virtual servers in the cloud on demand. Scale from one to ten thousand in minutes. " * 6
    path, dur = generate_voiceover(
        test_text,
        "/tmp/test_voice.mp3"
    )
    assert Path(path).exists() and Path(path).stat().st_size > 0
    assert dur > 0
    print(f"  Duration: {dur:.1f}s | Path: {path}")
    print(f"✅ voiceover OK")

def test_subtitle_generator():
    from services.subtitle_generator import generate_subtitles
    script = "Ever wondered how Netflix serves millions of streams simultaneously? Amazon EC2 is the backbone. EC2 stands for Elastic Compute Cloud. You get virtual servers you can launch in seconds. Need one server today and a thousand tomorrow? EC2 auto-scales with you. Follow for daily AWS tips."
    path = generate_subtitles(script, 40.0, "/tmp/test_subs.srt")
    content = Path(path).read_text()
    entries = [l for l in content.split("\n") if l.strip().isdigit()]
    assert "-->" in content and len(entries) > 3
    print(f"  Subtitle entries: {len(entries)}")
    print(f"✅ subtitle_generator OK")

def test_background_generator():
    from services.background_generator import generate_background
    from PIL import Image
    path = generate_background(TEST_SERVICE, "/tmp/test_bg.png")
    img  = Image.open(path)
    assert img.size == (1080, 1920), f"Wrong size: {img.size}"
    print(f"  Size: {img.size} | Path: {path}")
    print(f"✅ background_generator OK")

def test_video_composer():
    required = ["/tmp/test_voice.mp3", "/tmp/test_subs.srt", "/tmp/test_bg.png"]
    missing  = [f for f in required if not Path(f).exists()]
    if missing:
        print(f"⏭️  video_composer: SKIPPED (run voiceover+subtitle+background tests first)")
        print(f"   Missing: {missing}")
        return
    from services.video_composer import compose_video
    out = compose_video(
        service=TEST_SERVICE,
        script_data={
            "title": "EC2 Explained in 60 Seconds",
            "key_points": ["Virtual servers on demand","Scale up or down instantly","Pay per second","Choose right instance type"]
        },
        audio_path="/tmp/test_voice.mp3",
        subtitle_path="/tmp/test_subs.srt",
        background_path="/tmp/test_bg.png",
        output_path="/tmp/test_final.mp4",
        day_number=1
    )
    size = Path(out).stat().st_size / 1_000_000
    assert size > 1.0, f"Video too small: {size:.1f}MB"
    print(f"  Size: {size:.1f}MB | Path: {out}")
    print(f"✅ video_composer OK")
    print(f"  ▶️  Watch it: ffplay {out}")

if __name__ == "__main__":
    print("=" * 60)
    print("AWS TikTok Bot — Module Test Suite")
    print("=" * 60 + "\n")

    tests   = [
        test_aws_services_list,
        test_tracker,
        test_script_generator,
        test_subtitle_generator,
        test_background_generator,
        test_voiceover,
        test_video_composer,
    ]
    passed  = 0
    failed  = 0

    for test in tests:
        print(f"Running {test.__name__}...")
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"❌ {test.__name__} FAILED: {e}")
            failed += 1
        print()

    print("=" * 60)
    print(f"Results: {passed} passed | {failed} failed")
    print("=" * 60)
    if failed > 0:
        sys.exit(1)
