from repoguardian_demo.auth import is_valid_login, normalize_email


def test_normalize_email() -> None:
    assert normalize_email("  User@Example.COM ") == "user@example.com"


def test_is_valid_login() -> None:
    assert is_valid_login("user@example.com", "correct-password")
    assert not is_valid_login("missing-domain", "correct-password")
