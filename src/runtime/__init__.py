"""Runtime layer for application lifecycle and dependency injection."""

from __future__ import annotations

from src.repo import IPuzzleRepository, InMemoryPuzzleRepository
from src.repo.generator import PuzzleGenerator
from src.service import IGameEngine
from src.service.engine import GameEngine
from src.service.hint import HintService
from src.providers import IRandomProvider, RandomProvider, IHintProvider, HintProvider


class Container:
    """Dependency injection container for application services."""
    
    def __init__(self):
        """Initialize with default service implementations."""
        self._random_provider = RandomProvider()
        self._puzzle_repo = InMemoryPuzzleRepository()
        self._puzzle_generator = PuzzleGenerator(self._random_provider)
        self._game_engine = GameEngine(self._puzzle_repo)
        self._hint_service = HintService()
        self._hint_provider = HintProvider()
    
    @property
    def random_provider(self) -> IRandomProvider:
        """Get the random provider."""
        return self._random_provider
    
    @property
    def puzzle_repo(self) -> IPuzzleRepository:
        """Get the puzzle repository."""
        return self._puzzle_repo
    
    @property
    def puzzle_generator(self) -> PuzzleGenerator:
        """Get the puzzle generator."""
        return self._puzzle_generator
    
    @property
    def game_engine(self) -> IGameEngine:
        """Get the game engine."""
        return self._game_engine
    
    @property
    def hint_service(self):
        """Get the hint service."""
        return self._hint_service
    
    @property
    def hint_provider(self) -> IHintProvider:
        """Get the hint provider."""
        return self._hint_provider
