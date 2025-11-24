# Script using outdated doc signature (intentional error)
from auth import login  # relative import when run from src directory

# Developer followed outdated docs and passes username + password
try:
    token = login("alice", "password123")  # This will raise TypeError
    print("Token:", token)
except Exception as e:
    print("[ERROR]", type(e).__name__, str(e))