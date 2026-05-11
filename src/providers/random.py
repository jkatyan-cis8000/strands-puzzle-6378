"""Random provider implementation for board generation."""

from __future__ import annotations

import random
from typing import TypeVar

from src.types import Letter, Position
from src.providers import IRandomProvider
from src.config import GRID_WIDTH, GRID_HEIGHT
from src.utils import all_unique

T = TypeVar("T")


class RandomProvider(IRandomProvider):
    """Provider for random generation using standard library."""
    
    # Letter frequencies based on English language
    LETTER_POOL: list[str] = list("EEEEEEEEEEEEAAAAAAAAAIIIIIIIIIOOOOOOOONNNNNN"
                                   "RRRRRRTTTTTTLLLLSSSSUUUDDDDGGGBBCCMMPPFFHHVVWWYY"
                                   "KJXQZ")
    
    def __init__(self, seed: int | None = None):
        """Initialize with optional random seed."""
        self._rng = random.Random(seed)
    
    def generate_letter(self) -> Letter:
        """Generate a random letter."""
        return Letter(self._rng.choice(self.LETTER_POOL))
    
    def shuffle(self, items: list[T]) -> list[T]:
        """Shuffle a list and return it."""
        result = items.copy()
        self._rng.shuffle(result)
        return result
    
    def generate_grid(self, theme_words: list[str]) -> list[list[Letter]]:
        """Generate a grid with the given theme words placed."""
        # Initialize empty grid
        grid: list[list[Letter]] = [
            [Letter("") for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)
        ]
        
        # Place theme words
        for word in theme_words:
            self._place_word(grid, word)
        
        # Fill remaining cells with random letters
        for row in range(GRID_HEIGHT):
            for col in range(GRID_WIDTH):
                if not grid[row][col]:
                    grid[row][col] = self.generate_letter()
        
        return grid
    
    def _place_word(self, grid: list[list[Letter]], word: str) -> bool:
        """Try to place a word in the grid. Returns True if successful."""
        word_len = len(word)
        
        # Try placing in various positions and directions
        for _ in range(100):  # Max attempts
            row = self._rng.randint(0, GRID_HEIGHT - 1)
            col = self._rng.randint(0, GRID_WIDTH - 1)
            direction = self._rng.choice([(0, 1), (1, 0), (1, 1), (1, -1)])
            
            if self._can_place_word(grid, word, row, col, direction):
                self._do_place_word(grid, word, row, col, direction)
                return True
        
        return False
    
    def _can_place_word(
        self, grid: list[list[Letter]], word: str, 
        row: int, col: int, direction: tuple[int, int]
    ) -> bool:
        """Check if a word can be placed at the given position."""
        dr, dc = direction
        word_len = len(word)
        
        # Check bounds
        end_row = row + (word_len - 1) * dr
        end_col = col + (word_len - 1) * dc
        
        if end_row < 0 or end_row >= GRID_HEIGHT:
            return False
        if end_col < 0 or end_col >= GRID_WIDTH:
            return False
        
        # Check for conflicts (empty cells only)
        for i, letter in enumerate(word):
            check_row = row + i * dr
            check_col = col + i * dc
            cell = grid[check_row][check_col]
            if cell and cell != Letter(letter):
                return False
        
        return True
    
    def _do_place_word(
        self, grid: list[list[Letter]], word: str,
        row: int, col: int, direction: tuple[int, int]
    ) -> None:
        """Actually place a word in the grid."""
        dr, dc = direction
        for i, letter in enumerate(word):
            check_row = row + i * dr
            check_col = col + i * dc
            grid[check_row][check_col] = Letter(letter)
