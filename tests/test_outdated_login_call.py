import pytest
from src.auth import login, login_legacy

# Failing test based on outdated docs: expects ability to pass username + password
# This test represents the mistaken understanding from the old documentation.

def test_login_with_username_password_outdated():
    # Intentionally calling with two args to trigger TypeError
    with pytest.raises(TypeError):
        login("alice", "password123")

# Optional: A passing test reflecting the new signature for comparison

def test_login_with_email_new_signature():
    token = login("alice@example.com")
    assert token.startswith("token-for-alice@example.com")


def test_login_legacy_emits_warning_and_returns_token():
    with pytest.warns(DeprecationWarning):
        token = login_legacy("alice@example.com", "password123")
    assert token == "token-for-alice@example.com"