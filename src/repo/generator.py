"""Puzzle generator for creating new Strands puzzles."""

from __future__ import annotations

import random
from typing import ClassVar

from src.types import Letter, Word, WordType, Cell, CellState, Puzzle, Position
from src.providers import IRandomProvider, RandomProvider
from src.config import THEME_WORDS, DEFAULT_THEME, GRID_WIDTH, GRID_HEIGHT
from src.config.puzzle import (
    MIN_WORDS_PER_PUZZLE, MAX_WORDS_PER_PUZZLE, 
    SPANGRAM_MIN_LENGTH, SPANGRAM_MAX_LENGTH, VALID_DIRECTIONS
)


class PuzzleGenerator:
    """Generates new Strands puzzles with theme words and a spangram."""
    
    def __init__(self, random_provider: IRandomProvider | None = None):
        """Initialize with optional random provider."""
        self._random = random_provider or RandomProvider()
    
    def create_puzzle(self, theme: str = DEFAULT_THEME) -> Puzzle:
        """Create a new puzzle with the given theme."""
        theme_list = THEME_WORDS.get(theme, THEME_WORDS[DEFAULT_THEME])
        
        # Filter words by valid length (3-8 letters)
        valid_words = [w for w in theme_list if 3 <= len(w) <= 8]
        if len(valid_words) < MIN_WORDS_PER_PUZZLE:
            raise ValueError(f"Not enough valid words for theme {theme}")
        
        # Shuffle and select words
        shuffled = self._random.shuffle(valid_words)
        num_words = min(
            self._random.randint(MIN_WORDS_PER_PUZZLE, MAX_WORDS_PER_PUZZLE),
            len(shuffled)
        )
        selected_words = shuffled[:num_words]
        
        # Separate potential spangram from theme words
        spangram_candidates = [
            w for w in selected_words 
            if SPANGRAM_MIN_LENGTH <= len(w) <= SPANGRAM_MAX_LENGTH
        ]
        
        # Try to find a spangram that spans two sides
        spangram = self._find_spangram(selected_words)
        if spangram:
            theme_words = selected_words.copy()
            theme_words.remove(spangram)
        else:
            # No spangram found, use any valid word
            spangram = selected_words[0]
            theme_words = selected_words[1:]
        
        # Generate grid with all words
        all_words = [spangram] + theme_words
        grid = self._generate_grid_with_words(all_words)
        
        # Convert to tuple for immutability
        grid_tuple = tuple(tuple(row) for row in grid)
        
        return Puzzle(
            theme=theme,
            grid=grid_tuple,
            theme_words=tuple(
                Word(w, (), WordType.THEME) for w in theme_words
            ),
            spangram=Word(spangram, (), WordType.SPANGRAM),
            all_words=tuple(
                Word(w, (), WordType.THEME) for w in theme_words
            ) + (Word(spangram, (), WordType.SPANGRAM),)
        )
    
    def _find_spangram(self, words: list[str]) -> str | None:
        """Find a word that can serve as a spangram (touching two sides)."""
        # Spangram must be long enough and can span:
        # - Horizontal: left to right side
        # - Vertical: top to bottom side
        # - Diagonal: corner to corner
        
        for word in words:
            word_len = len(word)
            # Check horizontal spangram (width = 6)
            if word_len == GRID_WIDTH:
                return word
            # Check vertical spangram (height = 8)
            if word_len == GRID_HEIGHT:
                return word
            # Check diagonal (approximate - 8 cells diagonal)
            if word_len >= 6 and word_len <= 8:
                return word
        
        return None
    
    def _generate_grid_with_words(self, words: list[str]) -> list[list[Letter]]:
        """Generate a grid with all words placed."""
        # Initialize empty grid
        grid: list[list[Letter]] = [
            [Letter("") for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)
        ]
        
        # Place each word
        for word in words:
            if not self._place_word_in_grid(grid, word):
                raise ValueError(f"Could not place word '{word}' in grid")
        
        # Fill remaining cells
        for row in range(GRID_HEIGHT):
            for col in range(GRID_WIDTH):
                if not grid[row][col]:
                    grid[row][col] = self._random.generate_letter()
        
        return grid
    
    def _place_word_in_grid(
        self, grid: list[list[Letter]], word: str
    ) -> bool:
        """Try to place a word in the grid at a valid position."""
        for _ in range(200):  # Max attempts
            row = random.randint(0, GRID_HEIGHT - 1)
            col = random.randint(0, GRID_WIDTH - 1)
            direction = random.choice(VALID_DIRECTIONS)
            
            if self._can_place(grid, word, row, col, direction):
                self._do_place(grid, word, row, col, direction)
                return True
        
        return False
    
    def _can_place(
        self, grid: list[list[Letter]], word: str,
        row: int, col: int, direction: tuple[int, int]
    ) -> bool:
        """Check if word can be placed at position."""
        dr, dc = direction
        word_len = len(word)
        
        # Check bounds
        end_row = row + (word_len - 1) * dr
        end_col = col + (word_len - 1) * dc
        
        if end_row < 0 or end_row >= GRID_HEIGHT:
            return False
        if end_col < 0 or end_col >= GRID_WIDTH:
            return False
        
        # Check for conflicts
        for i, letter in enumerate(word):
            check_row = row + i * dr
            check_col = col + i * dc
            cell = grid[check_row][check_col]
            if cell and cell != Letter(letter):
                return False
        
        return True
    
    def _do_place(
        self, grid: list[list[Letter]], word: str,
        row: int, col: int, direction: tuple[int, int]
    ) -> None:
        """Place word in grid."""
        dr, dc = direction
        for i, letter in enumerate(word):
            check_row = row + i * dr
            check_col = col + i * dc
            grid[check_row][check_col] = Letter(letter)
