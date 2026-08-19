MAX_IMAGE_MB = 10
SUPPORTED_IMAGE_TYPES = {"image/png", "image/jpeg"}


def normalize_content_type(content_type: str) -> str:
    return content_type.strip().lower()


def can_upload_image(size_mb: int, content_type: str) -> bool:
    return size_mb <= MAX_IMAGE_MB and normalize_content_type(content_type) in SUPPORTED_IMAGE_TYPES


def validate_upload(size_mb: int, content_type: str) -> str | None:
    """Return an error message if the upload is invalid, or None if it's OK."""
    normalized = normalize_content_type(content_type)

    if normalized not in SUPPORTED_IMAGE_TYPES:
        accepted = ", ".join(sorted(SUPPORTED_IMAGE_TYPES))
        return (
            f"Unsupported file type: {content_type}. "
            f"Accepted types: {accepted}"
        )

    if size_mb > MAX_IMAGE_MB:
        return (
            f"File too large: {size_mb} MB. "
            f"Maximum allowed size: {MAX_IMAGE_MB} MB"
        )

    return None
