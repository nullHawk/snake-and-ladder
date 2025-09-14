"""Demo script to show the game in action."""
import sys
from pathlib import Path

# Add src directory to path
src_path = Path(__file__).parent / "src"
sys.path.insert(0, str(src_path))

from board import BoardFactory
from dice import StandardDice
from entities import Player
from game import Game
from observers import ConsoleObserver


def demo_game():
    """Run a demo game."""
    print("=" * 60)
    print("Snake and Ladder Game Demo")
    print("=" * 60)
    print()
    
    # Create board using Factory Pattern
    board = BoardFactory.create_default_board()
    
    # Create players
    players = [
        Player(id=1, name="Alice"),
        Player(id=2, name="Bob"),
        Player(id=3, name="Charlie"),
    ]
    
    # Create dice using Strategy Pattern
    dice = StandardDice()
    
    # Create game
    game = Game(board, players, dice)
    
    # Attach console observer
    console_observer = ConsoleObserver(verbose=True)
    game.attach_observer(console_observer)
    
    # Start game
    game.start()
    
    # Play game
    max_turns = 200  # Safety limit
    turn_count = 0
    
    print("Game simulation running...")
    print("(This may take a moment)\n")
    
    while not game.is_game_over() and turn_count < max_turns:
        winner = game.play_turn()
        turn_count += 1
    
    if turn_count >= max_turns:
        print("\n⚠️  Game ended due to maximum turn limit")
    
    # Display final result
    winner = game.get_winner()
    if winner:
        print(f"\n{'='*60}")
        print(f"🏆 Final Result: {winner.name} is the winner! 🏆")
        print(f"📊 Total turns played: {turn_count}")
        print(f"{'='*60}\n")
    else:
        print("\n⚠️  No winner (game ended unexpectedly)\n")


if __name__ == "__main__":
    demo_game()

