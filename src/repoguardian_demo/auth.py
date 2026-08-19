def normalize_email(value: str) -> str:
    return value.strip().lower()


def has_supported_domain(email: str) -> bool:
    return "." in normalize_email(email).split("@")[-1]


def is_valid_login(email: str, password: str) -> bool:
    normalized = normalize_email(email)
    return "@" in normalized and has_supported_domain(normalized) and len(password) >= 8
