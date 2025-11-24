import warnings


def login(email: str) -> str:
    """
    Authenticate with an email address.
    
    Parameters:
        email (str): Valid email address for authentication.
        
    Returns:
        str: Authentication token.
        
    Raises:
        ValueError: If email format is invalid.
        
    Example:
        >>> token = login("alice@example.com")
        >>> token.startswith("token-for-alice@example.com")
        True
    """
    if "@" not in email:
        raise ValueError("Invalid email format")
    return f"token-for-{email}"


def login_legacy(username: str, password: str) -> str:
    """
    DEPRECATED: Legacy login using username and password.
    
    This function is provided for backward compatibility only.
    Do not use in new code. Use login(email) instead.
    
    Parameters:
        username (str): User's username (legacy).
        password (str): User's password (legacy).
        
    Returns:
        str: Authentication token.
        
    Raises:
        DeprecationWarning: Always warns about deprecation.
        
    Note:
        This is a compatibility shim. New code should use login(email).
    """
    warnings.warn(
        "login_legacy(username, password) is deprecated. Use login(email) instead.",
        DeprecationWarning,
        stacklevel=2
    )
    # For backward compatibility: construct email from username if possible
    # In a real app, you'd look up the user in a database
    email = f"{username}@legacy.example.com"
    return login(email)