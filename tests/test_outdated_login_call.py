import pytest
import warnings
from src.auth import login, login_legacy


# Test 1: Correct API usage with email (should pass)
def test_login_with_email_new_signature():
    """Test the correct, current API signature."""
    token = login("alice@example.com")
    assert token == "token-for-alice@example.com"
    assert token.startswith("token-for-")


# Test 2: Multiple correct calls with different emails
def test_login_with_different_emails():
    """Test that different emails produce different tokens."""
    token1 = login("alice@example.com")
    token2 = login("bob@company.com")
    assert token1 != token2
    assert "alice@example.com" in token1
    assert "bob@company.com" in token2


# Test 3: Invalid email format (should raise ValueError)
def test_login_with_invalid_email():
    """Test that invalid email format raises ValueError."""
    with pytest.raises(ValueError, match="Invalid email format"):
        login("alice")


# Test 4: Outdated API call (should raise TypeError)
def test_login_with_username_password_outdated():
    """
    Test the outdated signature: login(username, password).
    This represents the mistaken understanding from old documentation.
    Should raise TypeError because login() only accepts 1 argument.
    """
    with pytest.raises(TypeError, match="takes 1 positional argument but 2 were given"):
        login("alice", "password123")


# Test 5: Legacy wrapper function (should work with deprecation warning)
def test_login_legacy_with_deprecation_warning():
    """
    Test the deprecated login_legacy wrapper function.
    Should work but emit a deprecation warning.
    """
    with warnings.catch_warnings(record=True) as w:
        warnings.simplefilter("always")
        token = login_legacy("alice", "password123")
        
        # Verify token was created
        assert token == "token-for-alice@example.com"
        
        # Verify deprecation warning was issued
        assert len(w) == 1
        assert issubclass(w[0].category, DeprecationWarning)
        assert "deprecated" in str(w[0].message).lower()


# Test 6: Legacy wrapper with different usernames
def test_login_legacy_multiple_users():
    """Test that legacy wrapper works for multiple users."""
    with warnings.catch_warnings(record=True):
        warnings.simplefilter("always")
        token1 = login_legacy("alice", "pass1")
        token2 = login_legacy("bob", "pass2")
        
        assert token1 == "token-for-alice@example.com"
        assert token2 == "token-for-bob@example.com"
        assert token1 != token2