"""
Example script showing correct login() usage.

This demonstrates the canonical API for the authentication module.

Usage: python correct_login_example.py
"""

from auth import login


def main():
    """Example of correct login() usage."""
    print("=" * 60)
    print("Correct Login API Usage Example")
    print("=" * 60)
    print()
    
    # Example 1: Basic usage
    print("Example 1: Basic login with email")
    print("-" * 60)
    email = "alice@example.com"
    print(f"Calling: login('{email}')")
    token = login(email)
    print(f"Result: {token}")
    print()
    
    # Example 2: Different email domain
    print("Example 2: Login with different domain")
    print("-" * 60)
    email = "bob@company.org"
    print(f"Calling: login('{email}')")
    token = login(email)
    print(f"Result: {token}")
    print()
    
    # Example 3: Error handling
    print("Example 3: Error handling for invalid email")
    print("-" * 60)
    invalid_email = "not-an-email"
    print(f"Calling: login('{invalid_email}')")
    try:
        token = login(invalid_email)
    except ValueError as e:
        print(f"Caught expected error: {e}")
    print()
    
    print("=" * 60)
    print("All examples completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    main()
