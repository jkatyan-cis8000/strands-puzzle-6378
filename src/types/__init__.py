"""Core type definitions for the Strands puzzle game."""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
from typing import NewType, TypeVar

# Basic types
Letter = NewType("Letter", str)
Row = int
Col = int
Position = tuple[Row, Col]
T = TypeVar("T")


class CellState(Enum):
    """State of a cell on the board."""
    HIDDEN = "hidden"       # Not yet discovered
    SELECTED = "selected"   # Currently being selected by player
    REVEALED = "revealed"   # Part of a discovered word


class WordType(Enum):
    """Type of word in the puzzle."""
    THEME = "theme"         # Themed word
    SPANGRAM = "spangram"   # The special word touching two sides
    NON_THEME = "non_theme" # Non-theme word (found for hints)


@dataclass(frozen=True)
class Cell:
    """A single cell on the board."""
    letter: Letter
    state: CellState = CellState.HIDDEN


@dataclass(frozen=True)
class Word:
    """A word discovered on the board."""
    text: str
    positions: tuple[Position, ...]
    word_type: WordType = WordType.THEME


@dataclass(frozen=True)
class Puzzle:
    """A complete puzzle with words and metadata."""
    theme: str
    grid: tuple[tuple[Cell, ...], ...]  # 6x8 immutable grid
    theme_words: tuple[Word, ...]       # Theme words (excluding spangram)
    spangram: Word                      # The spangram word
    all_words: tuple[Word, ...]         # All words including spangram
    
    @property
    def width(self) -> int:
        """Grid width."""
        return len(self.grid[0]) if self.grid else 0
    
    @property
    def height(self) -> int:
        """Grid height."""
        return len(self.grid) if self.grid else 0


@dataclass
class GameState:
    """Current state of a game session."""
    puzzle: Puzzle
    discovered_words: tuple[Word, ...]  # Words found so far
    score: int = 0
    hints_revealed: int = 0
    non_theme_words_found: int = 0
    
    @property
    def is_complete(self) -> bool:
        """Check if all words have been found."""
        return len(self.discovered_words) == len(self.puzzle.all_words)
