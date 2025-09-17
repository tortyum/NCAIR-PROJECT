# game.py
# Contains the core Hangman gameplay logic with multiple difficulties and ASCII art.

from words import get_random_word
from accounts import User
from typing import Literal

HANGMAN_PICS = [
"""
 +---+
     |
     |
     |
    ===""",
"""
 +---+
 O   |
     |
     |
    ===""",
"""
 +---+
 O   |
 |   |
     |
    ===""",
"""
 +---+
 O   |
/|   |
     |
    ===""",
"""
 +---+
 O   |
/|\\  |
     |
    ===""",
"""
 +---+
 O   |
/|\\  |
/    |
    ===""",
"""
 +---+
 O   |
/|\\  |
/ \\  |
    ==="""
]

def play_game(user: User) -> None:
    """
    Run a single round of Hangman for the given user.

    Args:
        user (User): The current user or guest.
    """
    # Difficulty selection
    print("\\nSelect difficulty: easy, medium, hard")
    difficulty: Literal["easy", "medium", "hard"] = input("Enter difficulty: ").strip().lower()  # type: ignore
    if difficulty == "easy":
        lives = 10
    elif difficulty == "medium":
        lives = 7
    else:
        lives = 5

    word = get_random_word(difficulty)
    guessed: set[str] = set()
    incorrect: int = 0

    # Main game loop
    while incorrect < lives:
        display_word = " ".join(c if c in guessed else "_" for c in word)
        print("\n" + HANGMAN_PICS[min(incorrect, len(HANGMAN_PICS)-1)])
        print(f"Word: {display_word}")
        print(f"Guessed letters: {', '.join(sorted(guessed))}")
        print(f"Lives left: {lives - incorrect}")

        guess = input("Enter a letter: ").strip().lower()
        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input.")
            continue

        if guess in guessed:
            print("Already guessed.")
            continue

        guessed.add(guess)
        if guess not in word:
            incorrect += 1
        if all(c in guessed for c in word):
            print(f"Congratulations {user.name}! You guessed the word: {word}")
            user.session_wins += 1
            user.session_plays += 1
            return

    print(f"Game over! The word was: {word}")
    user.session_losses += 1
    user.session_plays += 1
