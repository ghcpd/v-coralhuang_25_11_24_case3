# Authentication API (Canonical Documentation)

This project demonstrates a small authentication API. The canonical login
function has the following signature:

```python
login(email: str) -> str
```

Usage:

```python
from src.auth import login

token = login("alice@example.com")
print(token)
```

Outdated Example (Do Not Use)
--------------------------------

The file `docs/README_OUTDATED.md` contains an intentionally outdated example for
debugging and evaluation: it documents `login(username, password)` which will
either fail or should be replaced by the legacy wrapper if a migration path is
in place.

Compatibility
-------------

A deprecated compatibility wrapper `login_legacy(username, password)` is
available in `src/auth.py`. It emits a DeprecationWarning and delegates to the
canonical API using the provided `username` as the email. Prefer using
`login(email)`.

Running tests
-------------

Install dependencies and run tests (cross-platform):

Unix/macOS:
  ./setup.sh
  ./test.sh

Windows PowerShell:
  ./setup.ps1
  ./test.ps1

One-Click (recommended):
  1. Install requirements. 2. Run tests.

Files of interest
-----------------
 - `src/auth.py` - canonical login and optional legacy wrapper
 - `src/reproduce_error.py` - demo of the outdated vs current usage
 - `docs/README_OUTDATED.md` - intentionally outdated documentation
 - `tests/test_outdated_login_call.py` - tests that demonstrate new behavior and legacy wrapper

License: MIT
