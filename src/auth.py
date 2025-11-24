import warnings


def login(email: str) -> str:
    """
    Current signature: login(email: str) -> str
    
    Authenticates a user with their email address.
    
    Args:
        email: User's email address (must contain '@')
    
    Returns:
        Authentication token string
    
    Raises:
        ValueError: If email format is invalid
    """
    if "@" not in email:
        raise ValueError("Invalid email format")
    return f"token-for-{email}"


def login_legacy(username: str, password: str) -> str:
    """
    DEPRECATED: Old signature for backward compatibility.
    
    This function is deprecated and will be removed in a future version.
    Use login(email) instead.
    
    Args:
        username: Username (converted to email format)
        password: Password (ignored in this implementation)
    
    Returns:
        Authentication token string
    """
    warnings.warn(
        "login_legacy is deprecated. Use login(email) instead.",
        DeprecationWarning,
        stacklevel=2
    )
    # Convert username to email format for compatibility
    email = f"{username}@example.com"
    return login(email)