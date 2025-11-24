"""Simple authentication module.

Canonical API:
    login(email: str) -> str

Deprecated compatibility wrapper:
    login_legacy(username: str, password: str) -> str

The core semantics remain: `login(email)` is the canonical function used by the
rest of the repository. The legacy wrapper will warn when used and will either
call the canonical function (if a valid email is passed) or raise a clear
error message instructing the developer to use the canonical API.
"""
from __future__ import annotations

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
    Deprecated wrapper preserving the old two-argument signature.

    - Emits a `DeprecationWarning`.
    - If `username` already looks like an email (contains `@`), passes it to
      the canonical `login` function.
    - Otherwise, raises a `ValueError` explaining the API change.

    NOTE: This does NOT change the canonical `login` semantics; it only provides
    a deliberate compatibility path for migration.
    """
    warnings.warn(
        "login(username, password) is deprecated. Use login(email) instead.",
        DeprecationWarning,
    )
    # The legacy call only supports an email-like username for now.
    if "@" in username:
        return login(username)
    raise ValueError(
        "Legacy login only supports email-like usernames. Use login(email) with an email address."
    )