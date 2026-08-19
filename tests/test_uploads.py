from repoguardian_demo.uploads import can_upload_image, validate_upload


def test_can_upload_image() -> None:
    assert can_upload_image(5, "image/png")
    assert not can_upload_image(20, "image/png")
    assert not can_upload_image(5, "text/plain")


def test_validate_upload_ok() -> None:
    assert validate_upload(5, "image/png") is None
    assert validate_upload(5, "image/jpeg") is None


def test_validate_upload_unsupported_type() -> None:
    err = validate_upload(5, "text/plain")
    assert err is not None
    assert "Unsupported file type" in err
    assert "text/plain" in err
    assert "Accepted types:" in err


def test_validate_upload_too_large() -> None:
    err = validate_upload(20, "image/png")
    assert err is not None
    assert "File too large" in err
    assert "20 MB" in err
