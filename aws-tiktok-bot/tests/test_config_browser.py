import pytest

import config


@pytest.mark.parametrize("env, expected", [
    ({}, (False, None)),
    ({"TIKTOK_HEADLESS": "", "TIKTOK_BROWSER_CHANNEL": ""}, (False, None)),
    ({"TIKTOK_HEADLESS": "true"}, (True, None)),
    ({"TIKTOK_HEADLESS": "FALSE", "TIKTOK_BROWSER_CHANNEL": "chrome"}, (False, "chrome")),
    ({"TIKTOK_HEADLESS": "1", "TIKTOK_BROWSER_CHANNEL": " Chrome "}, (True, "chrome")),
    ({"TIKTOK_HEADLESS": "maybe", "TIKTOK_BROWSER_CHANNEL": "firefox"}, (False, None)),
])
def test_browser_settings(env, expected):
    assert config.browser_settings(env) == expected


@pytest.mark.parametrize("value, default, expected", [
    (None, True, True), ("", False, False), ("yes", False, True), ("off", True, False),
    ("On", False, True), ("0", True, False), ("nonsense", True, True),
])
def test_parse_bool(value, default, expected):
    assert config.parse_bool(value, default) is expected


def test_default_is_visible_browser():
    # Headless Chromium crashes on TikTok Studio, so the default must be headed
    assert config.parse_bool(None, False) is False
    assert config.TIMEZONE  # always set (defaults to Asia/Kathmandu)
