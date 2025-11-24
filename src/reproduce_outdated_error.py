"""
Intentional failure script to reproduce the outdated login(username, password) call.
Run: python -m src.reproduce_outdated_error
"""
from src.auth import login

try:
    # Developer follows outdated docs: this will raise TypeError
    login("alice", "password123")
except Exception as e:
    print("[ERROR]", type(e).__name__, str(e))
