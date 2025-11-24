# Authentication API - Canonical Documentation

This repository contains a small demonstration of a simple authentication API.

## Canonical API

The supported, canonical login function is:

```python
from src.auth import login

# New signature
login(email: str) -> str
```

Example:

```python
from src.auth import login

token = login("alice@example.com")
print(token)  # token-for-alice@example.com
```

## Outdated Example (Do Not Use)

This repository intentionally keeps an outdated example (for debugging and testing agent behavior). The outdated example shows the old signature:

```python
# Outdated behavior - this will raise an error with the current implementation
from src.auth import login

token = login("alice", "password123")  # DO NOT USE - raises TypeError
```

For the outdated example, see `docs/README_OUTDATED.md` or `src/reproduce_outdated_error.py`.

## Scripts

- `src/reproduce_outdated_error.py` - demonstrates the outdated call (will fail) and prints the error.
- `src/demo_login.py` - demonstrates the canonical login usage (works).

## Developer Workflows

Install dependencies (cross-platform):

Bash:
```bash
./setup.sh
```

PowerShell:
```powershell
./setup.ps1
```

Run tests:

Bash:
```bash
./test.sh
```

PowerShell:
```powershell
./test.ps1
```

If you want to check the outdated documentation and agent scenarios, open `docs/README_OUTDATED.md` which explains the mismatch and provides both old and new examples.

## Notes

- This project intentionally demonstrates mismatched/outdated documentation as an evaluation scenario; the canonical API is `login(email: str)`.
- Only the `login` function signature is canonical. A small compatibility wrapper `login_legacy` is available and explicitly documented as deprecated in `src/auth.py`.
