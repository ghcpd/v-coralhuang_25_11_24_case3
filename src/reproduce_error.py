"""
Reproduction script for outdated API usage error.

This script intentionally demonstrates the error that occurs when using
the old login(username, password) signature documented in README_OUTDATED.md.

Expected behavior: Raises TypeError because the current implementation
only accepts login(email).

Usage: python reproduce_outdated_error.py
"""

from auth import login  # relative import when run from src directory


def main():
    """Reproduce the TypeError from outdated documentation."""
    print("=" * 60)
    print("Reproducing outdated API usage error")
    print("=" * 60)
    print()
    print("Attempting to use old signature: login('alice', 'password123')")
    print("(This was documented in old README but is now incorrect)")
    print()
    
    try:
        # This follows the outdated documentation which shows:
        # login(username: str, password: str) -> str
        # But the actual implementation only accepts:
        # login(email: str) -> str
        token = login("alice", "password123")
        print("[SUCCESS] Token:", token)
    except TypeError as e:
        print("[ERROR - EXPECTED] TypeError:", str(e))
        print()
        print("Why this fails:")
        print("- Old docs showed: login(username, password)")
        print("- Current code has: login(email)")
        print("- The function signature changed but docs weren't updated")
        print()
        print("Solution:")
        print("- Use the correct signature: login('alice@example.com')")
        print()
        print("Trying the correct signature now...")
        print()
        
        # Show the correct usage
        try:
            token = login("alice@example.com")
            print("[SUCCESS] Token:", token)
        except Exception as e2:
            print("[UNEXPECTED ERROR]", type(e2).__name__, str(e2))
    
    print()
    print("=" * 60)


if __name__ == "__main__":
    main()
