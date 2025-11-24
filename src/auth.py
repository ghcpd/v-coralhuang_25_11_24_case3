import warnings


def login(email: str) -> str:
    """
    New signature (updated code): login(email: str) -> str
    Returns a fake token for demonstration.
    """
    if "@" not in email:
        raise ValueError("Invalid email format")
    return f"token-for-{email}"


def login_legacy(username: str, password: str) -> str:
    """
    Backwards-compatible wrapper for the old (outdated) signature:
        login(username, password)

    This is deprecated. It will emit a DeprecationWarning and map the
    username to an email (if username contains '@', it is used as-is,
    otherwise we make a best-effort email like username@example.com) and
    delegate to the canonical login(email: str).
    """
    warnings.warn(
        "login(username, password) is deprecated — use login(email: str) instead",
        DeprecationWarning,
    )

    if "@" in username:
        email = username
    else:
        email = f"{username}@example.com"

    return login(email)