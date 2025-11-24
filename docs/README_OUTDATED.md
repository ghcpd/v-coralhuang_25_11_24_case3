# Authentication API (Outdated Documentation)

This document intentionally contains an outdated example to be used as a debugging scenario for agents or tools.

## `login()` (documented, but outdated)

Documented (old) signature:
```python
login(username: str, password: str) -> str
```

- Parameters (as described in the outdated docs):
  - `username`: user name string
  - `password`: password string
- Return value: a token string on successful login.

Outdated example usage (will fail with the current implementation):
```python
from src.auth import login

token = login("alice", "password123")
print(token)
```

## Actual implementation (not reflected correctly in this outdated doc)

In the current source code, `login()` has been refactored to use an email-only signature:
```python
login(email: str) -> str
```

Only a single `email` parameter is required. For example:
```python
from src.auth import login

token = login("alice@example.com")
print(token)
```

Because this documentation still shows the old `login(username, password)` signature, any developer who follows it will see a runtime error similar to:

```text
TypeError: login() takes 1 positional argument but 2 were given
```

This mismatch between documentation and implementation is a concrete "Outdated docs" error case that can be fed to an agent for debugging or evaluation.

Note: For compatibility, the codebase provides a small, deprecated wrapper `login_legacy(username, password)` which:
- emits a DeprecationWarning,
- accepts an email-like `username` (if it contains `@`), and
- otherwise raises a `ValueError` explaining the API change.

The canonical usage remains `login(email: str)`.