def login(email: str) -> str:
    """
    New signature (updated code): login(email: str) -> str
    Returns a fake token for demonstration.

    This is the canonical API. Keep this function as-is; do not change its
    signature to maintain compatibility with existing code.
    """
    if "@" not in email:
        raise ValueError("Invalid email format")
    return f"token-for-{email}"


def login_legacy(username: str, password: str) -> str:
    """
    Deprecated compatibility wrapper that matches the old signature
    `login(username, password)`. It will emit a DeprecationWarning and
    delegate to the canonical `login(email)` function using the provided
    `username` value as the email. No password validation is performed;
    this wrapper exists only to support legacy call sites during migration.
    """
    import warnings

    warnings.warn(
        "login(username, password) is deprecated; use login(email) instead.",
        DeprecationWarning,
    )
    # Preserve existing semantics: username is expected to be an email.
    return login(username)