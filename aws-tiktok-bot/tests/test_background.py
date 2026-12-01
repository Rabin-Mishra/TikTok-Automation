from PIL import Image

from services.aws_services_list import AWS_SERVICES
from services.background_generator import CATEGORY_COLORS, SAFE_RIGHT, generate_background


def test_background_size(tmp_path, sample_service):
    path = generate_background(sample_service, str(tmp_path / "bg.png"))
    assert Image.open(path).size == (1080, 1920)


def test_category_badge_stays_out_of_right_edge(tmp_path):
    for s in AWS_SERVICES:
        if s["category"] == "Cost Management":   # widest badge text
            service = s
            break
    img = Image.open(generate_background(service, str(tmp_path / "bg.png"))).convert("RGB")
    accent = CATEGORY_COLORS["Cost Management"]["accent"]
    strip = [img.getpixel((x, y)) for x in range(1080 - SAFE_RIGHT, 1080) for y in range(60, 110)]
    assert accent not in strip
    left = [img.getpixel((x, 80)) for x in range(400, 1080 - SAFE_RIGHT)]
    assert accent in left  # the badge is still drawn


def test_unknown_category_uses_default(tmp_path, sample_service):
    svc = dict(sample_service, category="Not A Category")
    path = generate_background(svc, str(tmp_path / "bg.png"))
    assert Image.open(path).size == (1080, 1920)
