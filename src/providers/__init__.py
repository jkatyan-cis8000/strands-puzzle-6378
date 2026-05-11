"""Provider interfaces for cross-cutting concerns."""

from __future__ import annotations

from abc import ABC, abstractmethod

from src.types import Letter, Position, Puzzle
from src.config.puzzle import GRID_WIDTH, GRID_HEIGHT


class IRandomProvider(ABC):
    """Interface for random generation."""
    
    @abstractmethod
    def generate_letter(self) -> Letter:
        """Generate a random letter."""
        pass
    
    @abstractmethod
    def generate_grid(self, theme_words: list[str]) -> list[list[Letter]]:
        """Generate a grid with the given theme words placed."""
        pass
    
    @abstractmethod
    def shuffle(self, items: list[T]) -> list[T]:
        """Shuffle a list in place and return it."""
        pass


class IPuzzleGenerator(ABC):
    """Interface for puzzle generation."""
    
    @abstractmethod
    def create_puzzle(self, theme_words: list[str]) -> Puzzle:
        """Create a new puzzle with the given theme words."""
        pass
    
    @abstractmethod
    def validate_puzzle(self, puzzle: Puzzle) -> bool:
        """Validate that a puzzle is solvable and complete."""
        pass


# Type alias for generic shuffle
T = object  # Will be replaced by proper type
