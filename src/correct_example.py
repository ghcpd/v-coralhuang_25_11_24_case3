"""
Correct API Usage Example

This script demonstrates the CORRECT usage of the authentication API.
Use this as a reference for proper implementation.
"""

from auth import login, login_legacy

print("=" * 60)
print("CORRECT API USAGE EXAMPLES")
print("=" * 60)
print()

# Example 1: Correct modern API
print("Example 1: Using login(email)")
print("-" * 40)
try:
    token = login("alice@example.com")
    print(f"Success! Token: {token}")
except Exception as e:
    print(f"Error: {e}")

print()

# Example 2: Another correct call
print("Example 2: Using login(email) with different user")
print("-" * 40)
try:
    token = login("bob@company.com")
    print(f"Success! Token: {token}")
except Exception as e:
    print(f"Error: {e}")

print()

# Example 3: Legacy API (deprecated but functional)
print("Example 3: Using login_legacy(username, password) [DEPRECATED]")
print("-" * 40)
import warnings
with warnings.catch_warnings(record=True) as w:
    warnings.simplefilter("always")
    try:
        token = login_legacy("charlie", "mypassword")
        print(f"Success! Token: {token}")
        if w:
            print(f"Warning: {w[0].message}")
    except Exception as e:
        print(f"Error: {e}")

print()

# Example 4: Error handling for invalid email
print("Example 4: Error handling for invalid email format")
print("-" * 40)
try:
    token = login("invalid-email")
    print(f"Token: {token}")
except ValueError as e:
    print(f"Caught expected error: {e}")

print()
print("=" * 60)
print("All examples completed successfully!")
print("=" * 60)
