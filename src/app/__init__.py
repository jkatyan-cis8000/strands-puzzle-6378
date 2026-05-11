"""Application entry point for Strands puzzle game."""

from __future__ import annotations

import sys
from src.ui import ConsoleRenderer, ConsoleInputHandler
from src.runtime import Container


def run():
    """Run the main game loop."""
    container = Container()
    renderer = ConsoleRenderer()
    input_handler = ConsoleInputHandler()
    
    # Generate initial puzzle
    puzzle = container.puzzle_generator.create_puzzle()
    
    # Initialize game state
    game_state = container.game_engine.create_new_game(puzzle)
    
    # Main game loop
    while True:
        # Render current state
        print(renderer.render_board(game_state))
        print(renderer.render_status(game_state))
        print(renderer.render_discovered(game_state))
        
        # Get user input
        user_input = input_handler.get_input("\nEnter positions (e.g., 'A1 B2 C3') or command: ")
        
        # Parse command
        result = input_handler.parse_command(user_input)
        if result is None:
            print("Invalid input. Try again.")
            continue
        
        command, positions = result
        
        if command == 'quit':
            print("Thanks for playing!")
            break
        
        elif command == 'status':
            # Already displayed, just continue
            continue
        
        elif command == 'discovered':
            # Already displayed, just continue
            continue
        
        elif command == 'hint':
            if game_state.hints_revealed < 3:
                container.game_engine.reveal_hint(game_state)
                print("Hint revealed!")
            else:
                print("No hints remaining.")
        
        elif command == 'word':
            # Submit word
            result = container.game_engine.submit_word(game_state, positions)
            if result.is_new:
                print(f"Found: {result.word.text}!")
                if result.word.word_type == 'spangram':
                    print("🎉 SPANGRAM!")
            else:
                print("Word already found or invalid.")
        
        # Check win condition
        if container.game_engine.check_win_condition(game_state):
            print(renderer.render_board(game_state))
            print(f"Congratulations! Final score: {game_state.score}")
            break
