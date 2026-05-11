"""In-memory puzzle repository implementation."""

from __future__ import annotations

from src.repo import IPuzzleRepository, IGameStateRepository
from src.types import Puzzle, GameState


class InMemoryPuzzleRepository(IPuzzleRepository):
    """In-memory puzzle storage for development/testing."""
    
    def __init__(self):
        """Initialize empty repository."""
        self._puzzles: dict[str, Puzzle] = {}
        self._counter = 0
    
    def save_puzzle(self, puzzle: Puzzle) -> str:
        """Save a puzzle and return its unique ID."""
        puzzle_id = f"puzzle_{self._counter}"
        self._counter += 1
        self._puzzles[puzzle_id] = puzzle
        return puzzle_id
    
    def load_puzzle(self, puzzle_id: str) -> Puzzle:
        """Load a puzzle by its ID."""
        return self._puzzles[puzzle_id]
    
    def delete_puzzle(self, puzzle_id: str) -> None:
        """Delete a puzzle by its ID."""
        del self._puzzles[puzzle_id]
    
    def list_puzzles(self) -> list[str]:
        """List all available puzzle IDs."""
        return list(self._puzzles.keys())


class InMemoryGameStateRepository(IGameStateRepository):
    """In-memory game state storage for development/testing."""
    
    def __init__(self):
        """Initialize empty repository."""
        self._states: dict[str, GameState] = {}
        self._counter = 0
    
    def save_game_state(self, game_state: GameState, player_id: str) -> str:
        """Save a game state for a player and return the session ID."""
        session_id = f"session_{self._counter}"
        self._counter += 1
        self._states[session_id] = game_state
        return session_id
    
    def load_game_state(self, session_id: str) -> GameState:
        """Load a game state by session ID."""
        return self._states[session_id]
    
    def delete_game_state(self, session_id: str) -> None:
        """Delete a game state by session ID."""
        del self._states[session_id]
