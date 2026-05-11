# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

- src/types/__init__.py: Core type definitions for the game (Letter, Position, Word, CellState, GameState, etc.)
- src/types/board.py: Grid and cell type definitions
- src/types/game.py: Game state, player progress, word discovery types
- src/config/__init__.py: Game configuration constants (grid size, themes, etc.)
- src/utils/__init__.py: Pure helper functions (validation, transformations)
- src/providers/__init__.py: Cross-cutting providers interface
- src/providers/random.py: RNG provider for board generation
- src/providers/hint.py: Hint system provider
- src/repo/__init__.py: Repository interface and data access
- src/repo/puzzle_generator.py: Puzzle generation logic
- src/service/__init__.py: Service layer interface
- src/service/game_engine.py: Core game logic (validation, scoring, win condition)
- src/service/solver.py: Word search solver for puzzle validation
- src/runtime/__init__.py: Application lifecycle and dependency injection
- src/runtime/game_app.py: Main application entry point
- src/ui/__init__.py: UI layer interface
- src/ui/cli.py: CLI interface for the game

## Interfaces

### Types Layer
- `Letter` (str): Single character on the board
- `Position` (tuple[int, int]): (row, col) coordinates
- `Word` (NamedTuple): text: str, positions: list[Position]
- `CellState` (Enum): HIDDEN, REVEALED, SELECTED
- `WordType` (Enum): THEME, SPANGRAM, NON_THEME
- `GameState` (dataclass): board, discovered_words, score, hints_revealed

### Providers Layer
- `IRandomProvider`: generate_board(size, theme_words) -> list[list[Letter]]
- `IHintProvider`: should_reveal_hint(discovered_count) -> bool

### Repo Layer
- `IPuzzleGenerator`: create_puzzle(theme_words: list[str]) -> Puzzle
- `Puzzle` (dataclass): grid, solution_words, spangram

### Service Layer
- `IGameEngine`: 
  - find_words(board, discovered) -> list[FoundWord]
  - is_valid_word(word, positions) -> bool
  - check_win_condition(game_state) -> bool
- `FoundWord` (dataclass): word, word_type, positions
- `WordValidator` (dataclass): validate(board, path) -> Word | None

### UI Layer
- `IClientUI`: 
  - render_board(game_state) -> str
  - get_user_input() -> str
  - display_message(msg) -> None
- `Command` (Enum): FIND, HINT, PASS, QUIT

## Shared Data Structures

```python
# Grid dimensions
GRID_WIDTH = 6
GRID_HEIGHT = 8

# Data structures
Position = tuple[int, int]
Letter = str

class CellState(Enum):
    HIDDEN = "hidden"
    REVEALED = "revealed"
    SELECTED = "selected"

class WordType(Enum):
    THEME = "theme"
    SPANGRAM = "spangram"
    NON_THEME = "non_theme"

@dataclass
class Cell:
    letter: Letter
    state: CellState = CellState.HIDDEN

@dataclass 
class Word:
    text: str
    positions: list[Position]
    word_type: WordType

@dataclass
class GameState:
    grid: list[list[Cell]]
    discovered_words: list[Word]
    score: int = 0
    hints_revealed: int = 0
    non_theme_words_found: int = 0

@dataclass
class FoundWord:
    word: Word
    is_new: bool

@dataclass
class Puzzle:
    grid: list[list[Letter]]
    solution_words: list[Word]
    spangram: Word
```

## External Dependencies

- Standard library only (no external packages required)
- Uses Python's dataclasses, enum, and typing modules
