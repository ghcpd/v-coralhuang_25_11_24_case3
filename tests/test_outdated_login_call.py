import warnings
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


def test_login_legacy_with_email_uses_deprecation_warning_and_returns_token():
    # Calling the legacy wrapper with an email-like username should return a token
    # and also issue a DeprecationWarning.
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        token = login_legacy("alice@example.com", "ignored-password")
        assert token.startswith("token-for-alice@example.com")
        # There should be at least one warning and it should be a DeprecationWarning
        assert any(isinstance(warning.message, DeprecationWarning) for warning in w)


def test_login_legacy_with_unclear_username_raises():
    # The legacy wrapper intentionally refuses non-email usernames to avoid
    # silently accepting invalid inputs. This keeps semantics explicit.
    with pytest.raises(ValueError):
        login_legacy("alice", "password123")