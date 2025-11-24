# Authentication API - Corrected Documentation

## Overview

This project demonstrates proper API documentation and automated testing. The canonical authentication API uses email-based login.

## Canonical API: `login(email)`

### Signature
```python
def login(email: str) -> str
```

### Parameters
- **email** (str): A valid email address for the user to authenticate.

### Returns
- **str**: An authentication token on successful login.

### Raises
- **ValueError**: If the email format is invalid (must contain `@`).

### Example (Correct Usage)
```python
from src.auth import login

# Standard usage - email parameter only
token = login("alice@example.com")
print(f"Authenticated with token: {token}")
```

### Expected Output
```
Authenticated with token: token-for-alice@example.com
```

---

## Outdated Example (Do Not Use)

### Why This Doesn't Work

The following code was documented in older versions but **no longer works** with the current implementation:

```python
# OUTDATED - DO NOT USE
from src.auth import login

token = login("alice", "password123")  # TypeError!
print(token)
```

### Error
```
TypeError: login() takes 1 positional argument but 2 were given
```

### Reason
The `login()` function was refactored from a two-parameter signature `login(username, password)` to a single-parameter `login(email)` signature. This change simplifies the API and standardizes on email-based authentication.

---

## Quick Start

### Setup

**Windows (PowerShell):**
```powershell
.\setup.ps1
```

**Linux / macOS (Bash):**
```bash
bash setup.sh
```

### Run Tests

**Windows (PowerShell):**
```powershell
.\test.ps1
```

**Linux / macOS (Bash):**
```bash
bash test.sh
```

---

## Project Structure

```
.
├── README.md                    (this file - correct API docs)
├── docs/
│   └── README_OUTDATED.md       (intentional outdated docs for debugging)
├── src/
│   ├── __init__.py
│   ├── auth.py                  (canonical login implementation)
│   └── reproduce_outdated_error.py  (intentional failure scenario)
├── tests/
│   ├── __init__.py
│   └── test_outdated_login_call.py  (tests for both new & outdated usage)
├── requirements.txt             (Python dependencies)
├── setup.ps1                    (Windows setup script)
├── setup.sh                     (Linux/macOS setup script)
├── test.ps1                     (Windows test runner)
└── test.sh                      (Linux/macOS test runner)
```

---

## Testing

### Test Coverage

The test suite verifies:
1. **Correct Usage**: `login("alice@example.com")` succeeds
2. **Outdated Usage**: `login("alice", "password123")` raises `TypeError` (as expected)
3. **Invalid Email**: `login("invalid-email")` raises `ValueError`

### Running Tests

Tests require `pytest`. Run them with:

**All platforms:**
```bash
python -m pytest tests/ -v
```

Or use the provided scripts:
- `test.sh` (Linux/macOS)
- `test.ps1` (Windows)

---

## Technical Notes

- **Python Version**: 3.7+
- **Dependencies**: `pytest` (dev only, for testing)
- **Platform Support**: Windows, Linux, macOS
- **Language**: English only (all comments, docs, and code)

---

## Migration from Outdated API

If you have code using the old `login(username, password)` signature:

1. Update your login calls from:
   ```python
   token = login(username, password)
   ```
   to:
   ```python
   token = login(email)
   ```

2. Ensure you have a valid email address for authentication.

3. Verify your code passes the test suite:
   ```bash
   python -m pytest tests/
   ```

---

## Debugging

If you encounter a `TypeError: login() takes 1 positional argument but 2 were given`:

1. Check that you're using the correct signature: `login(email)` with **one** parameter only.
2. Review this documentation (especially the "Outdated Example" section).
3. See `docs/README_OUTDATED.md` for the historical context of the API change.
4. Run `reproduce_outdated_error.py` to see the error in action:
   ```bash
   python src/reproduce_outdated_error.py
   ```

---

## Contributing

When updating the authentication API, always:
- Update both the implementation and documentation
- Add test cases for any API changes
- Ensure backward compatibility or provide clear migration guides
- Keep all documentation in English
