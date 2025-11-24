# Authentication Example (Canonical)

This repository demonstrates a small authentication example where the canonical API is:

```python
login(email: str) -> str
```

Do NOT use the old `login(username, password)` signature — that version is intentionally retained in `docs/README_OUTDATED.md` as an example of an outdated doc that will cause runtime errors when followed.

Summary
- Canonical API: `src.auth.login(email: str) -> str` (returns a token string)
- Outdated docs (for debugging/evaluation): `docs/README_OUTDATED.md` — intentionally shows the old `login(username, password)` and demonstrates the runtime error.

Quick usage (canonical)
```python
from src.auth import login

token = login("alice@example.com")
print(token)
```

Outdated Example (Do Not Use)
---------------------------------
The outdated docs show `login(username, password)` and calling that will raise a `TypeError` with the current implementation. That outdated example is kept intentionally in `docs/README_OUTDATED.md` for debugging/evaluation — do not follow it when building code.

Scripts
- setup.sh — cross-platform setup helper for bash-like shells
- setup.ps1 — PowerShell setup script for Windows
- test.sh — runs tests with pytest on POSIX shells
- test.ps1 — runs tests with PowerShell on Windows

One-click commands

POSIX (Linux / macOS / Git Bash on Windows):

```bash
./setup.sh
./test.sh
```

PowerShell (Windows):

```powershell
.\setup.ps1
.\test.ps1
```

Files of interest
- `src/auth.py` — canonical implementation
- `src/reproduce_error.py` — intentionally demonstrates the outdated call (kept as a debug case)
- `docs/README_OUTDATED.md` — outdated documentation intentionally left for testing and debugging
- `tests/test_outdated_login_call.py` — tests that keep the outdated case isolated while verifying canonical usage

If you need to run a single test file locally, use:

```bash
python -m pytest tests/test_outdated_login_call.py -q
```

Thanks — the canonical API is `login(email: str)`, and the rest of the repo keeps an isolated, labeled outdated example for debugging.
