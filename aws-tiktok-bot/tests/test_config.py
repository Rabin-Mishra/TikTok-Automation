import config


def test_linkedin_url_is_the_correct_profile():
    assert config.LINKEDIN == "https://www.linkedin.com/in/er-rabin-mishra-3782ba214/"
    assert config.LINKEDIN_SHORT == "linkedin.com/in/er-rabin-mishra-3782ba214"


def test_short_urls():
    assert config.PORTFOLIO_SHORT == "rabinmishra.com.np"
    assert config.GITHUB_SHORT == "github.com/Rabin-Mishra"
    assert config.TIKTOK_PROFILE_URL == "https://www.tiktok.com/@......rabinnnn"


def test_no_module_keeps_its_own_owner_metadata():
    from pathlib import Path
    for path in list(Path("services").glob("*.py")) + [Path("main.py")]:
        text = path.read_text(encoding="utf-8")
        assert "OWNER METADATA" not in text, path
        assert "in/rabin-mishra-3782ba214" not in text, path
