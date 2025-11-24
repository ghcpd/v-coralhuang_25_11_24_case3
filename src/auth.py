"""Authentication API."""

from __future__ import annotations

import warnings

__all__ = ["login", "login_legacy"]


def login(email: str) -> str:
    """
    Canonical signature: login(email: str) -> str
    Returns a fake token for demonstration.
    """
    if "@" not in email:
        raise ValueError("Invalid email format")
    return f"token-for-{email}"


def login_legacy(username: str, password: str) -> str:
    """
    Deprecated wrapper for the old signature login(username, password).

    - Emits DeprecationWarning.
    - Treats `username` as an email; `password` is ignored in this demo.
    """
    warnings.warn(
        "login_legacy(username, password) is deprecated; use login(email) instead.",
        DeprecationWarning,
        stacklevel=2,
    )
    # Interpret username as email for backward compatibility in this demo context.
    return login(username)