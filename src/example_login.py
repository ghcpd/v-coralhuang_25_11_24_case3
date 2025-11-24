"""
Demonstrates the canonical login(email) usage.
Run: python -m src.example_login
"""
from src.auth import login

if __name__ == "__main__":
    email = "alice@example.com"
    token = login(email)
    print(token)
