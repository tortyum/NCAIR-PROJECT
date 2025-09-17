# words.py
# Contains lists of words for different difficulty levels and a helper to get a random word.

import random
from typing import Literal

# Words by difficulty
EASY_WORDS = ["cat", "dog", "tree", "book", "fish"]
MEDIUM_WORDS = ["python", "program", "hangman", "guitar", "laptop"]
HARD_WORDS = ["xylophone", "juxtapose", "quizzical", "mnemonic", "zephyr"]

def get_random_word(difficulty: Literal["easy", "medium", "hard"]) -> str:
    """
    Return a random word based on the difficulty level.

    Args:
        difficulty (str): "easy", "medium", or "hard"

    Returns:
        str: Randomly selected word.
    """
    if difficulty == "easy":
        return random.choice(EASY_WORDS)
    elif difficulty == "medium":
        return random.choice(MEDIUM_WORDS)
    else:
        return random.choice(HARD_WORDS)
