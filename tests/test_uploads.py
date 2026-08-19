from repoguardian_demo.uploads import can_upload_image


def test_can_upload_image() -> None:
    assert can_upload_image(5, "image/png")
    assert not can_upload_image(20, "image/png")
    assert not can_upload_image(5, "text/plain")
