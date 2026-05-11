"""Configuration constants for the Strands puzzle."""

from __future__ import annotations

from typing import Final

# Grid dimensions
GRID_WIDTH: Final[int] = 6
GRID_HEIGHT: Final[int] = 8

# Scoring
SCORE_PER_LETTER: Final[int] = 1
SCORE_SPANGRAM_BASE: Final[int] = 10
SCORE_SPANGRAM_MULTIPLIER: Final[int] = 2

# Hint system
NON_THEME_WORDS_PER_HINT: Final[int] = 3

# Game states
GAMEstates = {
    "PENDING": "pending",
    "IN_PROGRESS": "in_progress",
    "COMPLETED": "completed",
    "QUIT": "quit",
}

# Themed word lists for puzzle generation
# Each theme must have at least 4-6 words that can fit in a 6x8 grid
THEME_WORDS: Final[dict[str, list[str]]] = {
    "FRUIT": [
        "APPLE", "BANAN", "CHERRY", "DATE", "GRAPE", "LEMON", 
        "MANGO", "ORANGE", "PEACH", "PEAR", "PLUM", "TOMATO"
    ],
    "COLOR": [
        "RED", "BLUE", "GREEN", "YELLOW", "ORANGE", "PURPLE",
        "BLACK", "WHITE", "PINK", "BROWN", "GREY", "CYAN"
    ],
    "ANIMAL": [
        "CAT", "DOG", "LION", "TIGER", "BEAR", "WOLF",
        "FISH", "BIRD", "SEAL", "DEER", "MOSE", "HARE"
    ],
    "PLANET": [
        "MERCURY", "VENUS", "EARTH", "MARS", "JUPITER", "SATURN",
        "URANUS", "NEPTUNE", "PLUTO"
    ],
    "CITY": [
        "LONDON", "PARIS", "TOKYO", "BERLIN", "ROME", "MADRID",
        "BEIJING", "SYDNEY", "TORONTO", "DUBAI"
    ],
}

# Default theme for puzzle generation
DEFAULT_THEME: Final[str] = "FRUIT"
