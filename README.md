# Authentication API

> **Canonical API:** `login(email: str) -> str`

This repository demonstrates a simple authentication API and an **intentional** outdated-docs scenario for debugging and evaluation.

## Quickstart

1. **Install dependencies**
   - macOS/Linux: `./setup.sh`
   - Windows (PowerShell): `./setup.ps1`
2. **Run tests**
   - macOS/Linux: `./test.sh`
   - Windows (PowerShell): `./test.ps1`

## API

### `login(email: str) -> str`
```python
from src.auth import login

token = login("alice@example.com")
print(token)  # token-for-alice@example.com
```
- Validates that the input looks like an email (contains `@`).
- Returns a fake token string for demonstration.

### `login_legacy(username: str, password: str) -> str` *(deprecated)*
```python
from src.auth import login_legacy

token = login_legacy("alice@example.com", "password123")
```
- **Deprecated:** emits a `DeprecationWarning`.
- Treats `username` as an email; `password` is ignored in this demo.
- Provided only to ease migration from the outdated signature.

## Examples

- **Correct usage:** `python -m src.example_login`
- **Outdated failure case:** `python -m src.reproduce_outdated_error` (intentionally triggers `TypeError`)

## Outdated Example (Do Not Use)

The legacy two-argument call is preserved only as a negative/debug case:
```python
from src.auth import login

# DO NOT USE: will raise TypeError
login("alice", "password123")
```
See `docs/README_OUTDATED.md` for the intentionally stale documentation used in tests.

## Testing

- Tests cover:
  - Correct usage (`login(email)`)
  - Outdated usage error (`login(username, password)` raises `TypeError`)
  - Deprecated wrapper warning & behavior (`login_legacy`)

Run with `python -m pytest` or the provided scripts.

## Project Layout

```
README.md                 # This file (canonical docs)
docs/README_OUTDATED.md   # Intentional outdated docs
src/auth.py               # Implementation
src/example_login.py      # Correct usage script (added)
src/reproduce_outdated_error.py  # Intentional failure script
tests/                    # Pytest suite
```

## Notes

- No external services are called; tokens are fake strings.
- Keep English only (no Chinese text).
