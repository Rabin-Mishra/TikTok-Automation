import pytest


@pytest.fixture
def main_module(tmp_path, monkeypatch):
    # main.py creates logs/ and a log file at import time; keep that out of the repo
    monkeypatch.chdir(tmp_path)
    import main
    return main


def test_default_mode_is_once(main_module):
    args = main_module.parse_args([])
    assert not args.daemon


def test_daemon_flag(main_module):
    assert main_module.parse_args(["--daemon"]).daemon
    assert main_module.parse_args(["--once"]).once


def test_once_and_daemon_are_exclusive(main_module):
    with pytest.raises(SystemExit):
        main_module.parse_args(["--once", "--daemon"])
