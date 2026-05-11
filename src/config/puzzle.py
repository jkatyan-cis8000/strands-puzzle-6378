"""Configuration constants for puzzle generation."""

from __future__ import annotations

from typing import Final

# Puzzle generation settings
MIN_WORDS_PER_PUZZLE: Final[int] = 4
MAX_WORDS_PER_PUZZLE: Final[int] = 6
SPANGRAM_MIN_LENGTH: Final[int] = 5
SPANGRAM_MAX_LENGTH: Final[int] = 8

# Grid boundary checks
GRID_MIN_ROW: Final[int] = 0
GRID_MAX_ROW: Final[int] = 7
GRID_MIN_COL: Final[int] = 0
GRID_MAX_COL: Final[int] = 5

# Valid directions for word formation (row_offset, col_offset)
VALID_DIRECTIONS: Final[tuple[tuple[int, int], ...]] = (
    (0, 1),   # horizontal right
    (1, 0),   # vertical down
    (1, 1),   # diagonal down-right
    (1, -1),  # diagonal down-left
)
