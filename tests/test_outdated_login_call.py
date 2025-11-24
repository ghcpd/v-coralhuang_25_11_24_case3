import warnings
import pytest
from src.auth import login, login_legacy


# Legacy test: ensure deprecated wrapper exists and emits a warning
def test_login_with_username_password_deprecated():
    with pytest.warns(DeprecationWarning):
        token = login_legacy("alice@example.com", "password123")
    assert token == "token-for-alice@example.com"


def test_login_with_email_new_signature():
    token = login("alice@example.com")
    assert token == "token-for-alice@example.com"