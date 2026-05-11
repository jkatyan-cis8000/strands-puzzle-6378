"""Console input handler implementation."""

from __future__ import annotations

import re
from src.ui import IInputHandler
from src.types import Position
from src.config import GRID_WIDTH, GRID_HEIGHT


class ConsoleInputHandler(IInputHandler):
    """Input handler for console-based UI."""
    
    def get_input(self, prompt: str) -> str:
        """Get input from user."""
        return input(prompt)
    
    def parse_position(self, input_str: str) -> tuple[int, int] | None:
        """Parse user input into grid position."""
        # Accept formats like "A1", "a1", "1A", "1a"
        match = re.match(r'^([a-hA-H])([1-8])$', input_str.strip())
        if not match:
            return None
        
        col_char, row_char = match.groups()
        col = ord(col_char.upper()) - ord('A')
        row = int(row_char) - 1
        
        if row < 0 or row >= GRID_HEIGHT or col < 0 or col >= GRID_WIDTH:
            return None
        
        return (row, col)
    
    def parse_command(self, input_str: str) -> tuple[str, list[tuple[int, int]]] | None:
        """Parse input into command and positions."""
        input_str = input_str.strip()
        
        # Check for special commands
        if input_str.lower() == 'quit':
            return ('quit', [])
        if input_str.lower() == 'hint':
            return ('hint', [])
        if input_str.lower() == 'status':
            return ('status', [])
        if input_str.lower() == 'discovered':
            return ('discovered', [])
        
        # Parse position sequence
        positions = []
        tokens = input_str.split()
        
        for token in tokens:
            pos = self.parse_position(token)
            if pos is None:
                return None
            positions.append(pos)
        
        if not positions:
            return None
        
        return ('word', positions)
