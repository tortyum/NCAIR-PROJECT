# accounts.py
# Manages user accounts: guest users, registration, login, logout, and JSON persistence.

import json
from pathlib import Path
from typing import Dict, Any, List, Optional
from utils import get_valid_input, is_valid_password, generate_password

SAVE_DIR = Path("save")
ACCOUNTS_FILE = SAVE_DIR / "accounts.json"

# Ensure save directory and JSON file exist
SAVE_DIR.mkdir(exist_ok=True)
if not ACCOUNTS_FILE.exists():
    ACCOUNTS_FILE.write_text("[]")

class User:
    """
    Represents a user account or a guest session.
    """
    def __init__(self, name: str, username: str = "Guest") -> None:
        self.name: str = name
        self.username: str = username
        self.password: str = ""
        self.wins: int = 0
        self.losses: int = 0
        self.plays: int = 0
        self.session_wins: int = 0
        self.session_losses: int = 0
        self.session_plays: int = 0

def load_accounts() -> List[Dict[str, Any]]:
    """
    Load all accounts from the JSON file.
    """
    with open(ACCOUNTS_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []

def save_accounts(accounts: List[Dict[str, Any]]) -> None:
    """
    Save all accounts to the JSON file.
    """
    with open(ACCOUNTS_FILE, "w") as f:
        json.dump(accounts, f, indent=4)

def find_account(username: str) -> Optional[Dict[str, Any]]:
    """
    Find an account by username.
    """
    accounts = load_accounts()
    for account in accounts:
        if account["username"] == username:
            return account
    return None

def register_user() -> Optional[User]:
    """
    Handle new user registration.
    """
    accounts = load_accounts()

    # Username
    attempts = 0
    while attempts < 5:
        username = input("Enter desired username: ").strip()
        if not find_account(username):
            break
        print("Username already taken.")
        attempts += 1
    else:
        print("Max attempts reached. Returning to menu.")
        return None

    # Password
    method = get_valid_input("Enter password manually (m) or generate (g)? ", ["m", "g"])
    if method == "m":
        attempts = 0
        while attempts < 5:
            password = input("Enter password: ").strip()
            if is_valid_password(password):
                break
            print("Password does not meet security criteria.")
            attempts += 1
        else:
            print("Max attempts reached. Returning to menu.")
            return None
    else:
        password = generate_password()
        print(f"Generated password: {password}")

    # Name
    name = input("Enter the name to display: ").strip()

    # Create user
    user = User(name, username)
    user.password = password

    # Save account
    accounts.append({
        "name": user.name,
        "username": user.username,
        "password": user.password,
        "wins": 0,
        "losses": 0,
        "plays": 0,
        "session_wins": 0,
        "session_losses": 0,
        "session_plays": 0
    })
    save_accounts(accounts)
    print("Registration successful!")
    return user

def login_user() -> Optional[User]:
    """
    Handle user login.
    """
    accounts = load_accounts()
    attempts_user = 0
    while attempts_user < 5:
        username = input("Enter username: ").strip()
        account = find_account(username)
        if account:
            break
        print("Username not found.")
        attempts_user += 1
    else:
        print("Max attempts reached. Returning to menu.")
        return None

    attempts_pass = 0
    while attempts_pass < 5:
        password = input("Enter password: ").strip()
        if password == account["password"]:
            break
        print("Incorrect password.")
        attempts_pass += 1
    else:
        print("Max attempts reached. Returning to menu.")
        return None

    # Create user object
    user = User(account["name"], account["username"])
    user.password = account["password"]
    user.wins = account["wins"]
    user.losses = account["losses"]
    user.plays = account["plays"]
    return user

def update_account(user: User) -> None:
    """
    Save session results back to the JSON file.
    """
    accounts = load_accounts()
    for account in accounts:
        if account["username"] == user.username:
            account["wins"] += user.session_wins
            account["losses"] += user.session_losses
            account["plays"] += user.session_plays
            break
    save_accounts(accounts)
