import json

import pytest

import config
from services import tracker
from services.aws_services_list import AWS_SERVICES


@pytest.fixture
def progress_file(tmp_path, monkeypatch):
    path = tmp_path / "logs" / "progress.json"
    monkeypatch.setattr(tracker, "PROGRESS_FILE", path)
    tracker.initialize_tracker()
    return path


def test_initialize_creates_file(progress_file):
    data = json.loads(progress_file.read_text())
    assert data["total_services"] == config.SERIES_LENGTH
    assert data["current_day"] == 1
    assert data["completed"] == [] and data["failed"] == []


def test_initialize_is_idempotent(progress_file):
    tracker.mark_completed("EC2", "a.mp4")
    tracker.initialize_tracker()
    assert tracker.get_day_number() == 2


def test_next_service_skips_completed(progress_file):
    assert tracker.get_next_service()["name"] == AWS_SERVICES[0]["name"]
    tracker.mark_completed(AWS_SERVICES[0]["name"], "a.mp4")
    assert tracker.get_next_service()["name"] == AWS_SERVICES[1]["name"]


def test_only_confirmed_uploads_count(progress_file):
    tracker.mark_completed("EC2", "a.mp4", uploaded=True)
    tracker.mark_completed("Lambda", "b.mp4", uploaded=False)
    data = json.loads(progress_file.read_text())
    assert [c["uploaded"] for c in data["completed"]] == [True, False]
    assert data["stats"]["total_videos_created"] == 2
    assert data["stats"]["total_uploaded"] == 1


def test_failure_keeps_day_and_streak(progress_file):
    tracker.mark_completed("EC2", "a.mp4", uploaded=True)
    tracker.mark_failed("Lambda", "boom" * 200)
    data = json.loads(progress_file.read_text())
    assert data["current_day"] == 2
    assert data["stats"]["streak"] == 1  # a later attempt the same day can still publish
    assert len(data["failed"][0]["error"]) == 500
    assert tracker.get_next_service()["name"] == "Lambda"  # retried next run


def test_series_restarts_and_archives_when_done(progress_file):
    for s in AWS_SERVICES:
        tracker.mark_completed(s["name"], "x.mp4")
    service = tracker.get_next_service()
    assert service["name"] == AWS_SERVICES[0]["name"]
    assert tracker.get_day_number() == 1
    archives = sorted(progress_file.parent.glob("progress_*.json"))
    assert len(archives) == 1
    assert len(json.loads(archives[0].read_text())["completed"]) == len(AWS_SERVICES)


def test_stats(progress_file):
    tracker.mark_completed("EC2", "a.mp4")
    stats = tracker.get_stats()
    assert stats["done"] == 1
    assert stats["remaining"] == config.SERIES_LENGTH - 1
    assert stats["total"] == config.SERIES_LENGTH


def test_day_offset_keeps_public_numbering_increasing(progress_file):
    data = json.loads(progress_file.read_text())
    data["day_offset"] = 2
    progress_file.write_text(json.dumps(data))
    assert tracker.get_day_number() == 3
    tracker.mark_completed("EC2", "a.mp4")
    assert tracker.get_day_number() == 4
    assert json.loads(progress_file.read_text())["completed"][-1]["day"] == 3
