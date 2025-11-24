import pytest
from src.auth import login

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

def test_login_legacy_wrapper_deprecation():
    import warnings
    from src.auth import login_legacy

    # Ensure the legacy wrapper emits a DeprecationWarning and returns a usable token
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always", DeprecationWarning)
        token = login_legacy("alice", "password123")
        assert any(isinstance(ws.message, DeprecationWarning) for ws in w)

    assert token == "token-for-alice@example.com"