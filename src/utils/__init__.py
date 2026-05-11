"""Utility functions for the Strands puzzle."""

from __future__ import annotations

from typing import Iterable, TypeVar

T = TypeVar("T")


def all_unique(items: Iterable[T]) -> bool:
    """Check if all items in an iterable are unique."""
    seen = set()
    for item in items:
        if item in seen:
            return False
        seen.add(item)
    return True


def format_position(row: int, col: int) -> str:
    """Format a position as a string like 'A1'."""
    letter = chr(ord("A") + col)
    number = row + 1
    return f"{letter}{number}"


def format_positions(positions: list[tuple[int, int]]) -> str:
    """Format multiple positions as a comma-separated string."""
    return ", ".join(format_position(r, c) for r, c in positions)


def min_max(values: Iterable[int]) -> tuple[int, int]:
    """Return the minimum and maximum values from an iterable."""
    values = list(values)
    return (min(values), max(values))


def clamp(value: int, min_val: int, max_val: int) -> int:
    """Clamp a value between min and max."""
    return max(min_val, min(max_val, value))


def distance(p1: tuple[int, int], p2: tuple[int, int]) -> float:
    """Calculate Euclidean distance between two points."""
    return ((p1[0] - p2[0]) ** 2 + (p1[1] - p2[1]) ** 2) ** 0.5


def format_grid(grid: list[list[str]]) -> str:
    """Format a 2D grid as a readable string."""
    lines = []
    for row in grid:
        lines.append(" ".join(row))
    return "\n".join(lines)


def snake_to_pascal(string: str) -> str:
    """Convert snake_case to PascalCase."""
    return "".join(word.capitalize() for word in string.split("_"))
