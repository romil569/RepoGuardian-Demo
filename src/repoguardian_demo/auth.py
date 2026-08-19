def normalize_email(value: str) -> str:
    return value.strip().lower()


def is_valid_login(email: str, password: str) -> bool:
    return "@" in normalize_email(email) and len(password) >= 8
