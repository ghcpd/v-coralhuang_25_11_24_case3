"""
Canonical usage example for the current `login(email: str)` function.

Run this from the repo root with `python -m src.reproduce_example` or run it
from the `src` directory as needed.
"""

from src.auth import login, login_legacy

def main():
    # Correct (canonical) usage
    print("Canonical usage ->")
    token = login("alice@example.com")
    print("Token:", token)

    # Legacy wrapper (deprecated) — shows backward-compatible path and
    # emits a DeprecationWarning when used.
    print("\nLegacy wrapper (deprecated) ->")
    token2 = login_legacy("alice", "password123")
    print("Token (from legacy wrapper):", token2)

if __name__ == "__main__":
    main()
