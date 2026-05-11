"""Console renderer implementation."""

from __future__ import annotations

from src.ui import IRenderer
from src.types import GameState, WordType
from src.config import GRID_WIDTH, GRID_HEIGHT
from src.utils import format_grid, format_position


class ConsoleRenderer(IRenderer):
    """Renderer for console-based UI."""
    
    def render_board(self, game_state: GameState) -> str:
        """Render the puzzle grid to a string."""
        lines = []
        lines.append("=" * (GRID_WIDTH * 2 + 2))
        
        for row_idx, row in enumerate(game_state.puzzle.grid):
            line = "|"
            for col_idx, cell in enumerate(row):
                # Check if cell is part of a discovered word
                is_discovered = self._is_cell_discovered(
                    game_state, row_idx, col_idx
                )
                
                if is_discovered:
                    # Determine word type for coloring
                    cell_word = self._get_cell_word(
                        game_state, row_idx, col_idx
                    )
                    if cell_word.word_type == WordType.SPANGRAM:
                        # Yellow highlight
                        line += f"\033[93m{cell.letter}\033[0m "
                    else:
                        # Blue highlight
                        line += f"\033[94m{cell.letter}\033[0m "
                else:
                    line += f"{cell.letter} "
            
            line += "|"
            lines.append(line)
        
        lines.append("=" * (GRID_WIDTH * 2 + 2))
        return "\n".join(lines)
    
    def render_status(self, game_state: GameState) -> str:
        """Render game status including score and found words."""
        lines = []
        
        # Score
        lines.append(f"Score: {game_state.score}")
        
        # Hints
        hints_used = game_state.hints_revealed
        lines.append(f"Hints: {hints_used}")
        
        # Found words count
        found_count = len(game_state.discovered_words)
        total_count = len(game_state.puzzle.all_words)
        lines.append(f"Words found: {found_count}/{total_count}")
        
        # Remaining hints
        hints_remaining = self._calculate_hints_remaining(game_state)
        lines.append(f"Hints remaining: {hints_remaining}")
        
        return "\n".join(lines)
    
    def render_discovered(self, game_state: GameState) -> str:
        """Render list of discovered words."""
        if not game_state.discovered_words:
            return "No words found yet."
        
        lines = ["\nDiscovered words:"]
        
        spangrams = []
        theme_words = []
        
        for found in game_state.discovered_words:
            if found.word_type == WordType.SPANGRAM:
                spangrams.append(found.text)
            else:
                theme_words.append(found.text)
        
        if spangrams:
            lines.append(f"  🔻 Spangram: {', '.join(spangrams)}")
        
        if theme_words:
            lines.append(f"  🔵 Theme: {', '.join(theme_words)}")
        
        return "\n".join(lines)
    
    def _is_cell_discovered(
        self, game_state: GameState, row: int, col: int
    ) -> bool:
        """Check if a cell is part of a discovered word."""
        for found in game_state.discovered_words:
            for pos in found.positions:
                if pos[0] == row and pos[1] == col:
                    return True
        return False
    
    def _get_cell_word(
        self, game_state: GameState, row: int, col: int
    ):
        """Get the word containing a cell."""
        for found in game_state.discovered_words:
            for pos in found.positions:
                if pos[0] == row and pos[1] == col:
                    return found
        return None
    
    def _calculate_hints_remaining(self, game_state: GameState) -> int:
        """Calculate hints remaining based on non-theme words found."""
        from src.config import NON_THEME_WORDS_PER_HINT
        
        if game_state.non_theme_words_found == 0:
            return NON_THEME_WORDS_PER_HINT
        return NON_THEME_WORDS_PER_HINT - (
            game_state.non_theme_words_found % NON_THEME_WORDS_PER_HINT
        )
