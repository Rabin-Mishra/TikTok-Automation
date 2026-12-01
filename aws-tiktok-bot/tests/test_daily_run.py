"""Idempotent daily run: already posted, retry-upload-only, run lock, exit codes."""
import asyncio
import json
from datetime import date, timedelta
from pathlib import Path

import pytest

from services import tracker, uploader, notifier


@pytest.fixture
def m(tmp_path, monkeypatch):
    """main module running in an empty temp dir with every API and the uploader stubbed."""
    monkeypatch.chdir(tmp_path)
    import main
    (tmp_path / "logs").mkdir(exist_ok=True)
    (tmp_path / "output" / "videos").mkdir(parents=True)

    calls = {"api": [], "upload": [], "notify": []}

    def api_called(*a, **k):
        calls["api"].append(a)
        raise AssertionError("API must not be called")
    for mod, fn in ((main.script_generator, "generate_script"), (main.voiceover, "generate_voiceover")):
        monkeypatch.setattr(mod, fn, api_called)
    monkeypatch.setattr(notifier, "notify", lambda title, *a, **k: calls["notify"].append(title) or True)
    monkeypatch.setattr(main.uploader, "save_locally", lambda *a, **k: {})

    def set_upload(status):
        async def fake(video, caption):
            calls["upload"].append((video, caption))
            return status
        monkeypatch.setattr(main.uploader, "upload_with_status", fake)
    set_upload(uploader.UPLOAD_PUBLISHED)

    main.calls, main.set_upload = calls, set_upload
    return main


def write_progress(entries, **stats):
    data = {"total_services": 375, "completed": entries, "failed": [],
            "current_day": len(entries) + 1, "last_run": None,
            "stats": {"total_videos_created": len(entries), "total_uploaded": 0, "streak": 0, **stats}}
    Path("logs/progress.json").write_text(json.dumps(data))


def pending_entry(name="EC2", day_offset=0, **extra):
    d = (date.fromisoformat(tracker.local_today()) - timedelta(days=day_offset)).isoformat()
    video = f"output/videos/{name}.mp4"
    Path(video).write_bytes(b"mp4")
    Path(f"output/videos/{name}_caption.txt").write_text("caption text", encoding="utf-8")
    return {"name": name, "video_path": video, "caption_path": f"output/videos/{name}_caption.txt",
            "day": 3, "date": d, "uploaded": False, **extra}


def completed():
    return json.loads(Path("logs/progress.json").read_text())["completed"]


# ---- already posted today ----

def test_already_posted_today_exits_0_without_api(m):
    write_progress([{"name": "Batch", "video_path": "x.mp4", "uploaded": True,
                     "uploaded_on": tracker.local_today(), "date": tracker.local_today()}])
    assert m.run_locked() == m.EXIT_OK
    assert m.calls["api"] == [] and m.calls["upload"] == []


def test_force_overrides_already_posted(m, monkeypatch):
    write_progress([{"name": "Batch", "video_path": "x.mp4", "uploaded": True,
                     "uploaded_on": tracker.local_today()}])
    monkeypatch.setattr(m, "run_full_pipeline", lambda: 42)
    assert m.run_locked(force=True) == 42


def test_published_yesterday_does_not_block_today(m, monkeypatch):
    yesterday = (date.fromisoformat(tracker.local_today()) - timedelta(days=1)).isoformat()
    write_progress([{"name": "Batch", "video_path": "x.mp4", "uploaded": True, "uploaded_on": yesterday}])
    monkeypatch.setattr(m, "run_full_pipeline", lambda: 42)
    assert m.run_locked() == 42


# ---- retry only the upload ----

def test_created_not_uploaded_retries_only_upload(m):
    write_progress([pending_entry()])
    assert m.run_locked() == m.EXIT_OK
    assert m.calls["api"] == []
    assert m.calls["upload"] == [("output/videos/EC2.mp4", "caption text")]
    entry = completed()[0]
    assert entry["uploaded"] is True and entry["uploaded_on"] == tracker.local_today()
    assert any(t.startswith("Published") for t in m.calls["notify"])


def test_pending_from_an_earlier_day_is_uploaded_instead_of_a_new_video(m):
    write_progress([pending_entry(day_offset=1)])
    assert m.run_locked() == m.EXIT_OK
    assert len(m.calls["upload"]) == 1 and m.calls["api"] == []


def test_retry_upload_failure_exits_2_and_stays_pending(m):
    m.set_upload(uploader.UPLOAD_FAILED)
    write_progress([pending_entry()])
    assert m.run_locked() == m.EXIT_NOT_PUBLISHED
    entry = completed()[0]
    assert entry["uploaded"] is False and entry["upload_status"] == "failed"
    assert any(t.startswith("Upload failed") for t in m.calls["notify"])
    assert tracker.pending_upload()["name"] == "EC2"  # next attempt retries


def test_session_expired_sends_urgent_notification(m):
    m.set_upload(uploader.UPLOAD_SESSION_EXPIRED)
    write_progress([pending_entry()])
    assert m.run_locked() == m.EXIT_NOT_PUBLISHED
    assert any("session expired" in t.lower() for t in m.calls["notify"])


def test_unconfirmed_post_is_not_retried_automatically(m):
    write_progress([pending_entry(upload_status=uploader.UPLOAD_UNCONFIRMED)])
    assert m.run_locked() == m.EXIT_NOT_PUBLISHED
    assert m.calls["upload"] == []
    assert any(t.startswith("Check TikTok") for t in m.calls["notify"])
    # --force retries it
    assert m.run_locked(force=True) == m.EXIT_OK
    assert len(m.calls["upload"]) == 1


def test_missing_video_file_requeues_service(m, monkeypatch):
    entry = pending_entry()
    Path(entry["video_path"]).unlink()
    write_progress([entry])
    monkeypatch.setattr(m, "run_full_pipeline", lambda: 42)
    assert m.run_locked() == 42
    assert completed() == []


def test_mark_published(m):
    write_progress([pending_entry()])
    assert m.main(["--mark-published"]) == m.EXIT_OK
    assert completed()[0]["uploaded"] is True
    assert m.calls["upload"] == []


# ---- full pipeline exit codes ----

@pytest.fixture
def full_pipeline(m, monkeypatch):
    def script(service):
        return {"title": "t", "script": "word " * 140, "key_points": ["a"], "caption": "Day {DAY_NUMBER} cap"}

    def compose(service, script_data, audio, subs, bg, video, day):
        Path(video).write_bytes(b"mp4")
        return video
    monkeypatch.setattr(m.script_generator, "generate_script", script)
    monkeypatch.setattr(m.voiceover, "generate_voiceover", lambda text, path: (path, 50.0))
    monkeypatch.setattr(m.subtitle_generator, "generate_subtitles", lambda *a: a[2])
    monkeypatch.setattr(m.background_generator, "generate_background", lambda s, p: p)
    monkeypatch.setattr(m.video_composer, "compose_video", compose)
    write_progress([])
    return m


def test_full_pipeline_published_exit_0(full_pipeline):
    m = full_pipeline
    assert m.run_locked() == m.EXIT_OK
    entry = completed()[0]
    assert entry["name"] == "EC2" and entry["uploaded"] is True and entry["day"] == 1
    assert m.calls["upload"][0][1] == "Day 1 cap"
    stats = tracker.get_stats()
    assert stats["streak"] == 1


def test_full_pipeline_upload_failed_exit_2_then_next_run_retries_upload(full_pipeline):
    m = full_pipeline
    m.set_upload(uploader.UPLOAD_FAILED)
    assert m.run_locked() == m.EXIT_NOT_PUBLISHED
    assert completed()[0]["uploaded"] is False
    # 13:00 attempt: upload only, no regeneration
    m.set_upload(uploader.UPLOAD_PUBLISHED)
    m.script_generator.generate_script = None  # would raise TypeError if called
    assert m.run_locked() == m.EXIT_OK
    assert len(completed()) == 1 and completed()[0]["uploaded"] is True
    # 19:00 attempt: already posted
    assert m.run_locked() == m.EXIT_OK
    assert len(m.calls["upload"]) == 2


def test_pipeline_error_exit_1(full_pipeline, monkeypatch):
    m = full_pipeline

    def broken(service):
        raise RuntimeError("Gemini quota exceeded\ntraceback details")
    monkeypatch.setattr(m.script_generator, "generate_script", broken)
    assert m.run_locked() == m.EXIT_ERROR
    data = json.loads(Path("logs/progress.json").read_text())
    assert data["completed"] == [] and data["failed"][0]["name"] == "EC2"
    assert any(t.startswith("Pipeline error") for t in m.calls["notify"])


def test_uploader_exception_counts_as_not_published(full_pipeline, monkeypatch):
    m = full_pipeline

    async def raises(video, caption):
        raise RuntimeError("playwright exploded")
    monkeypatch.setattr(m.uploader, "upload_with_status", raises)
    assert m.run_locked() == m.EXIT_NOT_PUBLISHED
    assert completed()[0]["uploaded"] is False


# ---- run lock ----

def test_run_lock_prevents_overlap(m):
    write_progress([])
    with m.run_lock():
        with pytest.raises(m.RunLockedError):
            with m.run_lock():
                pass
        assert m.run_locked() == m.EXIT_ERROR
    with m.run_lock():  # released afterwards
        pass


# ---- uploader crash retry ----

@pytest.fixture
def attempts(monkeypatch):
    monkeypatch.setenv("TIKTOK_SESSION_ID", "sessionid=abc")
    seen = []

    def use(*statuses):
        it = iter(statuses)

        async def once(video, caption, session_id):
            seen.append(session_id)
            return next(it)
        monkeypatch.setattr(uploader, "_upload_once", once)
        real_sleep = asyncio.sleep
        monkeypatch.setattr(uploader.asyncio, "sleep", lambda s: real_sleep(0))
    return use, seen


def test_crash_is_retried_once_with_fresh_browser(attempts):
    use, seen = attempts
    use(uploader._UPLOAD_CRASHED, uploader.UPLOAD_PUBLISHED)
    assert asyncio.run(uploader.upload_with_status("v.mp4", "c")) == uploader.UPLOAD_PUBLISHED
    assert seen == ["abc", "abc"]


def test_second_crash_gives_up(attempts):
    use, seen = attempts
    use(uploader._UPLOAD_CRASHED, uploader._UPLOAD_CRASHED)
    assert asyncio.run(uploader.upload_with_status("v.mp4", "c")) == uploader.UPLOAD_FAILED
    assert len(seen) == 2


def test_other_failures_are_not_retried(attempts):
    use, seen = attempts
    use(uploader.UPLOAD_UNCONFIRMED)
    assert asyncio.run(uploader.upload_with_status("v.mp4", "c")) == uploader.UPLOAD_UNCONFIRMED
    assert len(seen) == 1


def test_crash_markers_and_session_cleaning():
    assert uploader.is_crash_error("Page.wait_for_selector: Target crashed ")
    assert uploader.is_crash_error("Target page, context or browser has been closed")
    assert uploader.is_crash_error("Browser closed.")
    assert not uploader.is_crash_error("Timeout 30000ms exceeded")
    assert uploader.clean_session_id(' sessionid="abc" ') == "abc"
    assert uploader.clean_session_id("sessionid:xyz") == "xyz"


# ---- streak ----

def test_streak_counts_consecutive_published_days():
    stats = {"streak": 0}
    tracker._bump_streak(stats, "2026-12-01")
    tracker._bump_streak(stats, "2026-12-02")
    tracker._bump_streak(stats, "2026-12-02")  # same day again: unchanged
    assert stats["streak"] == 2
    assert tracker.effective_streak(stats, today="2026-12-03") == 2   # today not done yet
    assert tracker.effective_streak(stats, today="2026-12-04") == 0   # a day was missed
    tracker._bump_streak(stats, "2026-12-05")
    assert stats["streak"] == 1
