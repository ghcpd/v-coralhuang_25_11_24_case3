"""
Reproduce Outdated API Error

This script intentionally uses the OUTDATED API signature to demonstrate
the TypeError that occurs when following old documentation.

Purpose: Debugging and testing scenario for documentation-code mismatch.

DO NOT USE THIS CODE IN PRODUCTION - It is intentionally incorrect!
"""

from auth import login  # relative import when run from src directory

print("=" * 60)
print("REPRODUCING OUTDATED API ERROR")
print("=" * 60)
print()
print("Attempting to call: login('alice', 'password123')")
print("This follows the OLD documentation: login(username, password)")
print()

# Developer followed outdated docs and passes username + password
try:
    token = login("alice", "password123")  # This will raise TypeError
    print("Token:", token)
except TypeError as e:
    print("[ERROR] TypeError occurred (as expected):")
    print(f"  {e}")
    print()
    print("Why this fails:")
    print("  - Old API: login(username, password)")
    print("  - New API: login(email)")
    print("  - The function now accepts only 1 argument, not 2")
    print()
    print("Correct usage:")
    print("  token = login('alice@example.com')")
except Exception as e:
    print("[ERROR]", type(e).__name__, str(e))