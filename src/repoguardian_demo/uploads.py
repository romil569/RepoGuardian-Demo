MAX_IMAGE_MB = 10


def can_upload_image(size_mb: int, content_type: str) -> bool:
    return size_mb <= MAX_IMAGE_MB and content_type in {"image/png", "image/jpeg"}
