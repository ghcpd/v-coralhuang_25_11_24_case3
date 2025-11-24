def login(email: str) -> str:
    """
    New signature (updated code): login(email: str) -> str
    Returns a fake token for demonstration.
    """
    if "@" not in email:
        raise ValueError("Invalid email format")
    return f"token-for-{email}"