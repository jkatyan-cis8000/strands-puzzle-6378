"""Game engine implementation for Strands logic."""

from __future__ import annotations

from src.repo import IPuzzleRepository
from src.types import GameState, Word, WordType, MoveResult, FoundWord, Puzzle


class GameEngine:
    """Game logic engine for Strands puzzle."""
    
    def __init__(self, puzzle_repo: IPuzzleRepository):
        """Initialize with puzzle repository."""
        self._puzzle_repo = puzzle_repo
    
    def start_game(self, puzzle_id: str) -> GameState:
        """Start a new game session for a puzzle."""
        puzzle = self._puzzle_repo.load_puzzle(puzzle_id)
        
        return GameState(
            puzzle=puzzle,
            discovered_words=(),
            score=0,
            hints_revealed=0,
            non_theme_words_found=0
        )
    
    def submit_word(self, game_state: GameState, word: str) -> MoveResult:
        """Submit a word found by the player."""
        found_words: list[FoundWord] = []
        score_change = 0
        
        all_words = {w.text: w for w in game_state.puzzle.all_words}
        
        if word in all_words:
            found_word = all_words[word]
            already_found = any(w.text == word for w in game_state.discovered_words)
            
            if not already_found:
                found_words.append(FoundWord(found_word, is_new=True))
                
                score_change = len(word)
                if found_word.word_type == WordType.SPANGRAM:
                    score_change = 10 + (len(word) - 5) * 2
                
                new_discovered = game_state.discovered_words + (found_word,)
                new_non_theme = game_state.non_theme_words_found
                
                if found_word.word_type == WordType.NON_THEME:
                    new_non_theme += 1
                
                new_state = GameState(
                    puzzle=game_state.puzzle,
                    discovered_words=new_discovered,
                    score=game_state.score + score_change,
                    hints_revealed=game_state.hints_revealed,
                    non_theme_words_found=new_non_theme
                )
                
                return MoveResult(
                    found_words=tuple(found_words),
                    score_change=score_change,
                    hints_unlocked=0
                )
        
        return MoveResult(
            found_words=tuple(found_words),
            score_change=0,
            hints_unlocked=0
        )
    
    def check_win_condition(self, game_state: GameState) -> bool:
        """Check if all words have been found."""
        return len(game_state.discovered_words) == len(game_state.puzzle.all_words)
    
    def get_word_at_position(
        self, game_state: GameState, positions: list[tuple[int, int]]
    ) -> str | None:
        """Get the word formed by a sequence of positions."""
        if not positions:
            return None
        
        word = ""
        for row, col in positions:
            if 0 <= row < game_state.puzzle.height and 0 <= col < game_state.puzzle.width:
                word += game_state.puzzle.grid[row][col].letter
            else:
                return None
        
        return word
