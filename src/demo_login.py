"""Demonstration of canonical `login(email)` usage."""

from src.auth import login


def main() -> None:
    token = login("alice@example.com")
    print("Token:", token)


if __name__ == "__main__":
    main()
