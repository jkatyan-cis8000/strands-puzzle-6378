"""UI layer for display and user interaction."""

from __future__ import annotations

from abc import ABC, abstractmethod

from src.types import GameState, MoveResult


class IRenderer(ABC):
    """Interface for rendering game state to display."""
    
    @abstractmethod
    def render_board(self, game_state: GameState) -> str:
        """Render the puzzle grid to a string."""
        pass
    
    @abstractmethod
    def render_status(self, game_state: GameState) -> str:
        """Render game status including score and found words."""
        pass
    
    @abstractmethod
    def render_discovered(self, game_state: GameState) -> str:
        """Render list of discovered words."""
        pass


class IInputHandler(ABC):
    """Interface for handling user input."""
    
    @abstractmethod
    def get_input(self, prompt: str) -> str:
        """Get input from user."""
        pass
    
    @abstractmethod
    def parse_position(self, input_str: str) -> tuple[int, int] | None:
        """Parse user input into grid position."""
        pass
    
    @abstractmethod
    def parse_command(self, input_str: str) -> tuple[str, list[tuple[int, int]]] | None:
        """Parse input into command and positions."""
        pass
