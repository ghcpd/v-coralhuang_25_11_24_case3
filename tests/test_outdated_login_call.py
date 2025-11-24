import pytest
import warnings
from src.auth import login, login_legacy


class TestCanonicalAPI:
    """Tests for the canonical login(email) API."""
    
    def test_login_with_valid_email(self):
        """Test successful login with valid email."""
        token = login("alice@example.com")
        assert token == "token-for-alice@example.com"
    
    def test_login_returns_token_with_email_prefix(self):
        """Test that token contains the email address."""
        token = login("bob@example.com")
        assert token.startswith("token-for-bob@example.com")
    
    def test_login_with_different_email(self):
        """Test login with another email."""
        token = login("charlie@example.com")
        assert "charlie@example.com" in token
    
    def test_login_with_invalid_email_no_at_sign(self):
        """Test that login raises ValueError for invalid email (no @ sign)."""
        with pytest.raises(ValueError, match="Invalid email format"):
            login("invalid-email")
    
    def test_login_with_invalid_email_only_at(self):
        """Test that login accepts email with only @ sign."""
        # This is a minimal valid email format for our purposes
        token = login("@example.com")
        assert "token-for-@example.com" in token


class TestOutdatedAPIUsage:
    """Tests demonstrating the outdated login(username, password) API."""
    
    def test_login_with_two_arguments_raises_typeerror(self):
        """
        Test that the outdated two-argument call raises TypeError.
        This is the documented incorrect usage from old docs.
        """
        with pytest.raises(TypeError):
            login("alice", "password123")
    
    def test_login_with_extra_arguments_raises_typeerror(self):
        """Test that login() with extra positional arguments fails."""
        with pytest.raises(TypeError):
            login("alice@example.com", "extra_arg")


class TestDeprecatedWrapper:
    """Tests for the login_legacy() deprecated wrapper function."""
    
    def test_login_legacy_issues_deprecation_warning(self):
        """Test that login_legacy issues a deprecation warning."""
        with pytest.warns(DeprecationWarning, match="login_legacy.*deprecated"):
            token = login_legacy("alice", "password123")
            assert token is not None
    
    def test_login_legacy_returns_valid_token(self):
        """Test that login_legacy still returns a valid token."""
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", DeprecationWarning)
            token = login_legacy("bob", "secret")
            assert token.startswith("token-for-bob@legacy.example.com")
    
    def test_login_legacy_constructs_legacy_email(self):
        """Test that login_legacy constructs email from username."""
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", DeprecationWarning)
            token = login_legacy("charlie", "pwd")
            assert "charlie@legacy.example.com" in token


class TestEdgeCases:
    """Edge case tests for the authentication API."""
    
    def test_login_with_empty_string(self):
        """Test that login with empty string raises ValueError."""
        with pytest.raises(ValueError, match="Invalid email format"):
            login("")
    
    def test_login_with_only_at_sign(self):
        """Test that login with only @ is technically valid."""
        token = login("@")
        assert token == "token-for-@"
    
    def test_login_with_complex_email(self):
        """Test login with complex email address."""
        complex_email = "user+tag@subdomain.example.co.uk"
        token = login(complex_email)
        assert complex_email in token
