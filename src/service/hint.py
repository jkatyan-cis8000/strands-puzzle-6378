"""Hint service implementation."""

from __future__ import annotations

import random
from src.service import IHintService
from src.types import GameState
from src.config import NON_THEME_WORDS_PER_HINT


class HintService:
    """Service for revealing hints in Strands puzzle."""
    
    def __init__(self, words_per_hint: int = NON_THEME_WORDS_PER_HINT):
        """Initialize with hint threshold."""
        self._words_per_hint = words_per_hint
    
    def reveal_hint(self, game_state: GameState) -> tuple[GameState, str]:
        """Reveal a hint for the current puzzle."""
        found_texts = {w.text for w in game_state.discovered_words}
        remaining_words = [
            w for w in game_state.puzzle.all_words 
            if w.text not in found_texts
        ]
        
        if not remaining_words:
            return game_state, "No hints available - all words found!"
        
        hint_word = random.choice(remaining_words)
        
        new_state = GameState(
            puzzle=game_state.puzzle,
            discovered_words=game_state.discovered_words,
            score=game_state.score,
            hints_revealed=game_state.hints_revealed + 1,
            non_theme_words_found=game_state.non_theme_words_found
        )
        
        message = f"Hint: Try finding '{hint_word.text}'!"
        return new_state, message
    
    def should_reveal_hint(self, game_state: GameState) -> bool:
        """Check if a hint should be revealed."""
        return (game_state.non_theme_words_found > 0 and 
                game_state.non_theme_words_found % self._words_per_hint == 0)
    
    def hints_remaining(self, game_state: GameState) -> int:
        """Calculate hints remaining based on non-theme words found."""
        if game_state.non_theme_words_found == 0:
            return self._words_per_hint
        return self._words_per_hint - (game_state.non_theme_words_found % self._words_per_hint)
