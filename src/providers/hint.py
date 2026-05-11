"""Hint system provider."""

from __future__ import annotations

from abc import ABC, abstractmethod

from src.config import NON_THEME_WORDS_PER_HINT


class IHintProvider(ABC):
    """Interface for hint system."""
    
    @abstractmethod
    def should_reveal_hint(self, non_theme_found: int) -> bool:
        """Check if a hint should be revealed based on non-theme words found."""
        pass
    
    @abstractmethod
    def hints_revealed(self, non_theme_found: int) -> int:
        """Calculate how many hints have been revealed."""
        pass
    
    @abstractmethod
    def remaining_hint_words(self, non_theme_found: int) -> int:
        """Calculate how many more non-theme words until next hint."""
        pass


class HintProvider(IHintProvider):
    """Provider for hint system based on non-theme word discovery."""
    
    def __init__(self, words_per_hint: int = NON_THEME_WORDS_PER_HINT):
        """Initialize with hint threshold."""
        self._words_per_hint = words_per_hint
    
    def should_reveal_hint(self, non_theme_found: int) -> bool:
        """Check if a hint should be revealed."""
        return non_theme_found > 0 and non_theme_found % self._words_per_hint == 0
    
    def hints_revealed(self, non_theme_found: int) -> int:
        """Calculate how many hints have been revealed."""
        return non_theme_found // self._words_per_hint
    
    def remaining_hint_words(self, non_theme_found: int) -> int:
        """Calculate how many more non-theme words until next hint."""
        return self._words_per_hint - (non_theme_found % self._words_per_hint)
