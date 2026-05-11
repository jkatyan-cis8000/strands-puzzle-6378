"""Service layer for game logic and rules."""

from __future__ import annotations

from abc import ABC, abstractmethod

from src.types import GameState, Word, MoveResult, FoundWord


class IGameEngine(ABC):
    """Interface for game logic engine."""
    
    @abstractmethod
    def start_game(self, puzzle_id: str) -> GameState:
        """Start a new game session for a puzzle."""
        pass
    
    @abstractmethod
    def submit_word(self, game_state: GameState, word: str) -> MoveResult:
        """Submit a word found by the player."""
        pass
    
    @abstractmethod
    def check_win_condition(self, game_state: GameState) -> bool:
        """Check if all words have been found."""
        pass
    
    @abstractmethod
    def get_word_at_position(
        self, game_state: GameState, positions: list[tuple[int, int]]
    ) -> str | None:
        """Get the word formed by a sequence of positions."""
        pass


class IHintService(ABC):
    """Interface for hint system."""
    
    @abstractmethod
    def reveal_hint(self, game_state: GameState) -> tuple[GameState, str]:
        """Reveal a hint for the current puzzle."""
        pass
    
    @abstractmethod
    def should_reveal_hint(self, game_state: GameState) -> bool:
        """Check if a hint should be revealed."""
        pass
