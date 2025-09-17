# utils.py
# Contains helper functions for user input validation, password checks, and password generation.

import random
import string
from typing import List

def get_valid_input(prompt: str, options: List[str]) -> str:
    """
    Repeatedly prompt the user until they provide a valid input from the options list.

    Args:
        prompt (str): The message displayed to the user.
        options (List[str]): The list of valid responses.

    Returns:
        str: The valid input selected by the user.
    """
    while True:
        val = input(prompt).strip().lower()
        if val in options:
            return val
        print(f"Invalid input. Choose from {options}.")

def is_valid_password(password: str) -> bool:
    """
    Check if the password meets security criteria:
        - At least one uppercase, one lowercase, one digit, one symbol
        - Maximum length: 16 characters

    Args:
        password (str): The password to validate.

    Returns:
        bool: True if valid, False otherwise.
    """
    if len(password) > 16:
        return False
    has_upper = any(c.isupper() for c in password)
    has_lower = any(c.islower() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(c in string.punctuation for c in password)
    return has_upper and has_lower and has_digit and has_symbol

def generate_password(length: int = 12) -> str:
    """
    Automatically generate a secure password meeting all validation criteria.

    Args:
        length (int): Desired password length (default 12).

    Returns:
        str: A randomly generated, valid password.
    """
    chars = string.ascii_letters + string.digits + string.punctuation
    while True:
        pwd = ''.join(random.choice(chars) for _ in range(length))
        if is_valid_password(pwd):
            return pwd
