"""Types specific to the game layer."""

from __future__ import annotations

from dataclasses import dataclass

from src.types import Word


@dataclass(frozen=True)
class FoundWord:
    """A word found by the player."""
    word: Word
    is_new: bool  # True if this word was just discovered


@dataclass(frozen=True)
class PuzzleMetadata:
    """Metadata about a puzzle."""
    theme: str
    spangram: Word
    total_words: int
    total_cells: int
    
    @property
    def is_complete(self) -> bool:
        """Check if all cells are filled."""
        return self.total_words == self.total_cells


@dataclass(frozen=True)
class MoveResult:
    """Result of a player move."""
    found_words: tuple[FoundWord, ...]
    score_change: int
    hints_unlocked: int  # Number of hints unlocked by this move
