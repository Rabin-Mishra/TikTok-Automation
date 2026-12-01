import pytest

from services import notifier


class _Resp:
    def raise_for_status(self):
        pass


@pytest.fixture
def posts(monkeypatch):
    calls = []
    monkeypatch.setattr(notifier.requests, "post", lambda *a, **k: calls.append((a, k)) or _Resp())
    return calls


def test_no_topic_sends_nothing(posts):
    assert notifier.notify("t", "m") is False
    assert posts == []


def test_sends_title_priority_tags(monkeypatch, posts):
    monkeypatch.setenv("NTFY_TOPIC", "test-topic")
    assert notifier.notify("Published: Day 3 - EC2 ✅", "EC2 is live", priority="low", tags=("tada",))
    (args, kwargs), = posts
    assert args[0] == "https://ntfy.sh/test-topic"
    assert kwargs["data"] == "EC2 is live".encode()
    assert kwargs["headers"]["Title"] == "Published: Day 3 - EC2"  # ASCII-only header
    assert kwargs["headers"]["Priority"] == "2"
    assert kwargs["headers"]["Tags"] == "tada"
    assert kwargs["timeout"] == 10


def test_errors_never_raise(monkeypatch):
    monkeypatch.setenv("NTFY_TOPIC", "test-topic")

    def boom(*a, **k):
        raise ConnectionError("offline")
    monkeypatch.setattr(notifier.requests, "post", boom)
    assert notifier.notify("t", "m") is False
    assert notifier.notify_pipeline_error("EC2", RuntimeError("x\ny")) is False


def test_event_priorities(monkeypatch, posts):
    monkeypatch.setenv("NTFY_TOPIC", "t")
    notifier.notify_published("EC2", 3)
    notifier.notify_upload_failed("EC2", 3, "failed")
    notifier.notify_pipeline_error("EC2", ValueError("first line\nsecond line"))
    notifier.notify_session_expired()
    prios = [k["headers"]["Priority"] for _, k in posts]
    assert prios == ["2", "4", "4", "5"]
    error_body = posts[2][1]["data"].decode()
    assert "first line" in error_body and "second line" not in error_body
    assert "TIKTOK_SESSION_ID" in posts[3][1]["data"].decode()
