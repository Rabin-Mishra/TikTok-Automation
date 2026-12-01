from services.uploader import caption_has_filename_prefix, save_locally


def test_caption_prefix_detection():
    video = "output/videos/20260625_Lightsail.mp4"
    assert caption_has_filename_prefix("20260625_LightsailAWS Lightsail ...", video)
    assert caption_has_filename_prefix("  20260625_Lightsail", video)
    assert not caption_has_filename_prefix("🔥 Lightsail explained", video)
    assert not caption_has_filename_prefix(None, video)


def test_save_locally_writes_caption(tmp_path, capsys):
    video = tmp_path / "20260625_EC2.mp4"
    result = save_locally(str(video), "Test caption #AWS", "EC2")
    assert result["status"] == "ready_for_manual_upload"
    assert open(result["caption_file"], encoding="utf-8").read() == "Test caption #AWS"
    assert "MANUAL UPLOAD INSTRUCTIONS" in capsys.readouterr().out
