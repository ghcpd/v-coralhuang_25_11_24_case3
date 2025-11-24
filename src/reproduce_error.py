"""
This script demonstrates the outdated doc usage and the correct, current usage.

Run from the repository root with:
    python -m src.reproduce_error

It will first attempt the outdated call signature (which will raise TypeError),
then show the correct example and the deprecated wrapper.
"""

from auth import login, login_legacy

print("Outdated call: login('alice', 'password') -> demonstrates failure")
try:
    # This will raise TypeError because the canonical login only accepts one arg
    token = login("alice", "password123")
    print("Token:", token)
except Exception as e:
    print("[ERROR]", type(e).__name__, str(e))

print("\nCorrect call: login('alice@example.com') -> works")
print("Token:", login("alice@example.com"))

print("\nLegacy wrapper: login_legacy(username, password) -> emits deprecation and works")
import warnings
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    token = login_legacy("alice@example.com", "password123")
    print("Deprecation warnings captured:", len(w) > 0)
    print("Token:", token)