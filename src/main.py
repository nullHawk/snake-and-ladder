"""Main entry point for Snake and Ladder game."""
from board import BoardFactory
from dice import StandardDice, WeightedDice
from entities import Player
from game import Game
from observers import ConsoleObserver


def play_game():
    """Play a game of Snake and Ladder."""
    # Create board using Factory Pattern
    board = BoardFactory.create_default_board()
    
    # Create players
    players = [
        Player(id=1, name="Alice"),
        Player(id=2, name="Bob"),
    ]
    
    # Create dice using Strategy Pattern
    dice = StandardDice()
    # Or use weighted dice: dice = WeightedDice([0.1, 0.1, 0.1, 0.2, 0.3, 0.2])
    
    # Create game
    game = Game(board, players, dice)
    
    # Attach console observer
    console_observer = ConsoleObserver(verbose=True)
    game.attach_observer(console_observer)
    
    # Start game
    game.start()
    
    # Play game
    max_turns = 1000  # Safety limit
    turn_count = 0
    
    while not game.is_game_over() and turn_count < max_turns:
        winner = game.play_turn()
        turn_count += 1
    
    if turn_count >= max_turns:
        print("Game ended due to maximum turn limit")
    
    # Display final result
    winner = game.get_winner()
    if winner:
        print(f"\n{'='*50}")
        print(f"Final Result: {winner.name} is the winner!")
        print(f"Number of turns played: {turn_count}")
        print(f"{'='*50}\n")


def play_interactive_game():
    """Play an interactive game where user can choose options."""
    print("\nWelcome to Snake and Ladder Game!")
    print("=" * 50)
    
    # Choose board type
    print("\nChoose board type:")
    print("1. Default 10x10 board")
    print("2. Compact 6x6 board")
    board_choice = input("Enter choice (1 or 2): ").strip()
    
    if board_choice == "2":
        board = BoardFactory.create_compact_board()
    else:
        board = BoardFactory.create_default_board()
    
    # Get number of players
    num_players = int(input("\nEnter number of players (2-4): "))
    players = []
    for i in range(num_players):
        name = input(f"Enter name for Player {i + 1}: ")
        players.append(Player(id=i + 1, name=name))
    
    # Choose dice type
    print("\nChoose dice type:")
    print("1. Standard fair dice")
    print("2. Weighted dice (higher probability for lower numbers)")
    dice_choice = input("Enter choice (1 or 2): ").strip()
    
    if dice_choice == "2":
        weights = [0.2, 0.2, 0.15, 0.15, 0.15, 0.15]
        dice = WeightedDice(weights)
    else:
        dice = StandardDice()
    
    # Create and start game
    game = Game(board, players, dice)
    console_observer = ConsoleObserver(verbose=True)
    game.attach_observer(console_observer)
    
    game.start()
    
    # Play game
    max_turns = 1000
    turn_count = 0
    
    while not game.is_game_over() and turn_count < max_turns:
        input(f"\nPress Enter for {game.get_current_player().name}'s turn...")
        winner = game.play_turn()
        turn_count += 1
    
    if turn_count >= max_turns:
        print("Game ended due to maximum turn limit")
    
    winner = game.get_winner()
    if winner:
        print(f"\n{'='*50}")
        print(f"Congratulations! {winner.name} won in {turn_count} turns!")
        print(f"{'='*50}\n")


if __name__ == "__main__":
    # Play auto game
    # play_game()
    
    # Play interactive game
    play_interactive_game()

