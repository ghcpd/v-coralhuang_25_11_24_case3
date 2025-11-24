"""Script that reproduces the outdated login signature error.

This script intentionally calls the old `login(username, password)` signature
to reproduce the TypeError caused by mismatched docs and implementation.
Run this file to see the error printed for debugging / educational purposes.
"""
from src.auth import login

if __name__ == "__main__":
    # Intentionally calling it wrong to reproduce a TypeError
    try:
        token = login("alice", "password123")  # This will raise TypeError
        print("Token:", token)
    except Exception as e:
        print("[ERROR]", type(e).__name__, str(e))
