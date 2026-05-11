"""Repository layer for puzzle persistence and retrieval."""

from __future__ import annotations

from abc import ABC, abstractmethod

from src.types import Puzzle, GameState


class IPuzzleRepository(ABC):
    """Interface for puzzle storage operations."""
    
    @abstractmethod
    def save_puzzle(self, puzzle: Puzzle) -> str:
        """Save a puzzle and return its unique ID."""
        pass
    
    @abstractmethod
    def load_puzzle(self, puzzle_id: str) -> Puzzle:
        """Load a puzzle by its ID."""
        pass
    
    @abstractmethod
    def delete_puzzle(self, puzzle_id: str) -> None:
        """Delete a puzzle by its ID."""
        pass
    
    @abstractmethod
    def list_puzzles(self) -> list[str]:
        """List all available puzzle IDs."""
        pass


class IGameStateRepository(ABC):
    """Interface for game state persistence."""
    
    @abstractmethod
    def save_game_state(self, game_state: GameState, player_id: str) -> str:
        """Save a game state for a player and return the session ID."""
        pass
    
    @abstractmethod
    def load_game_state(self, session_id: str) -> GameState:
        """Load a game state by session ID."""
        pass
    
    @abstractmethod
    def delete_game_state(self, session_id: str) -> None:
        """Delete a game state by session ID."""
        pass
