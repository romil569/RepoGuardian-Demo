import logging

logger = logging.getLogger(__name__)
MIN_PASSWORD_LENGTH = 8


def normalize_email(value: str) -> str:
    return value.strip().lower()


def has_supported_domain(email: str) -> bool:
    return "." in normalize_email(email).split("@")[-1]


def is_valid_login(email: str, password: str) -> bool:
    normalized = normalize_email(email)
    valid = "@" in normalized and has_supported_domain(normalized) and len(password) >= MIN_PASSWORD_LENGTH
    logger.info("login validation evaluated for normalized email domain")
    return valid
