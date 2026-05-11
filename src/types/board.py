"""Types specific to the board layer."""

from __future__ import annotations

from dataclasses import dataclass

from src.types import Letter, Position, Cell


@dataclass(frozen=True)
class GridSize:
    """Dimensions of the game grid."""
    width: int = 6
    height: int = 8


@dataclass(frozen=True)
class Line:
    """A line (word) on the board."""
    start: Position
    end: Position
    cells: tuple[Position, ...]
    
    @property
    def length(self) -> int:
        """Return the number of cells in this line."""
        return len(self.cells)
    
    @property
    def is_diagonal(self) -> bool:
        """Check if this line is diagonal."""
        (r1, c1), (r2, c2) = self.start, self.end
        return abs(r1 - r2) == abs(c1 - c2) and abs(r1 - r2) > 0
    
    @property
    def is_horizontal(self) -> bool:
        """Check if this line is horizontal."""
        (r1, _), (r2, _) = self.start, self.end
        return r1 == r2
    
    @property
    def is_vertical(self) -> bool:
        """Check if this line is vertical."""
        (_, c1), (_, c2) = self.start, self.end
        return c1 == c2
