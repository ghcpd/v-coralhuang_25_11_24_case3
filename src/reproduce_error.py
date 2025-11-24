"""
OUTDATED example (Do Not Use).

This script demonstrates the outdated call pattern shown in docs/README_OUTDATED.md:
    login(username, password)

It intentionally calls `login` with two positional arguments so that it raises a
TypeError with the current canonical implementation `login(email: str)`.

Keep this file as a labeled, isolated negative/debugging example.
Use `src/reproduce_example.py` for the correct usage example.
"""

from auth import login  # relative import when run from src directory

try:
    token = login("alice", "password123")  # expected to raise TypeError
    print("Token:", token)
except Exception as e:
    print("[OUTDATED EXAMPLE ERROR]", type(e).__name__, str(e))