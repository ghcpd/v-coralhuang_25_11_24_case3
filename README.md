# Authentication API - Correct Documentation

This is the official documentation for the Authentication API. All examples here use the current, correct API signature.

## Overview

This repository demonstrates proper API documentation and includes intentional "outdated docs" scenarios for debugging and testing purposes.

## Quick Start

### Setup (One-Click)

**Windows (PowerShell):**
```powershell
.\setup.ps1
```

**Linux/macOS:**
```bash
./setup.sh
```

### Run Tests (One-Click)

**Windows (PowerShell):**
```powershell
.\test.ps1
```

**Linux/macOS:**
```bash
./test.sh
```

## Current API: `login(email: str) -> str`

### Correct Signature

```python
login(email: str) -> str
```

**Parameters:**
- `email` (str): User's email address (must contain '@')

**Returns:**
- `str`: Authentication token

**Raises:**
- `ValueError`: If email format is invalid

### Correct Usage Examples

```python
from src.auth import login

# Correct: Pass email address
token = login("alice@example.com")
print(f"Success: {token}")
# Output: Success: token-for-alice@example.com

# Also correct: Different email
token = login("bob@company.com")
print(f"Success: {token}")
# Output: Success: token-for-bob@company.com
```

### Example Script

Run the correct example:
```bash
python src/correct_example.py
```

## Legacy Support: `login_legacy(username: str, password: str) -> str`

For backward compatibility, a deprecated wrapper function is available:

```python
from src.auth import login_legacy

# This works but logs a deprecation warning
token = login_legacy("alice", "password123")
# Output: WARNING: login_legacy is deprecated. Use login(email) instead.
```

**Note:** This function is deprecated and will be removed in a future version. Use `login(email)` instead.

## Outdated Example (Do Not Use)

The following example is **INTENTIONALLY INCORRECT** and kept for debugging/testing purposes:

```python
# WRONG - This will fail with TypeError
from src.auth import login

token = login("alice", "password123")  # TypeError: login() takes 1 positional argument but 2 were given
```

**Why it fails:** The old API signature `login(username, password)` was refactored to `login(email)` (single parameter). The outdated documentation in `docs/README_OUTDATED.md` still shows the old signature for debugging scenarios.

To see this error in action, run:
```bash
python src/reproduce_outdated_error.py
```

## Project Structure

```
.
├── README.md                          # This file (correct documentation)
├── docs/
│   └── README_OUTDATED.md            # Intentionally outdated documentation
├── src/
│   ├── auth.py                       # Authentication module
│   ├── correct_example.py            # Working example using correct API
│   └── reproduce_outdated_error.py   # Demonstrates the outdated API error
├── tests/
│   └── test_outdated_login_call.py   # Tests covering both scenarios
├── requirements.txt                   # Python dependencies
├── setup.ps1                          # Windows setup script
├── setup.sh                           # Linux/macOS setup script
├── test.ps1                           # Windows test script
└── test.sh                            # Linux/macOS test script
```

## Running Tests

The test suite includes:
1. **Positive tests**: Verify correct API usage works
2. **Legacy tests**: Verify deprecated wrapper works with warnings
3. **Negative tests**: Verify outdated API fails as expected

```bash
# Run all tests
pytest tests/

# Run with verbose output
pytest -v tests/

# Run specific test
pytest tests/test_outdated_login_call.py::test_login_with_email_new_signature
```

## Development Guidelines

1. **Always use** `login(email)` in new code
2. **Do not follow** examples in `docs/README_OUTDATED.md` (they are intentionally wrong)
3. **Run tests** before committing changes
4. **Keep** the outdated scenario for debugging/evaluation purposes

## Troubleshooting

### TypeError: login() takes 1 positional argument but 2 were given

**Cause:** You're using the old API signature `login(username, password)`

**Solution:** Update to the new signature `login(email)`

```python
# Old (wrong)
token = login("alice", "password123")

# New (correct)
token = login("alice@example.com")
```

### ValueError: Invalid email format

**Cause:** The email parameter doesn't contain '@'

**Solution:** Provide a valid email address

```python
# Wrong
token = login("alice")

# Correct
token = login("alice@example.com")
```

## Requirements

- Python 3.7 or higher
- pytest (for running tests)

See `requirements.txt` for complete dependencies.

## License

This is a demonstration project for documentation-code mismatch debugging.
