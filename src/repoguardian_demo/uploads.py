MAX_IMAGE_MB = 10
SUPPORTED_IMAGE_TYPES = {"image/png", "image/jpeg"}


def normalize_content_type(content_type: str) -> str:
    return content_type.strip().lower()


def can_upload_image(size_mb: int, content_type: str) -> bool:
    return size_mb <= MAX_IMAGE_MB and normalize_content_type(content_type) in SUPPORTED_IMAGE_TYPES
