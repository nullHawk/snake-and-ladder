"""Main game logic for Snake and Ladder."""
from typing import List, Optional
from board import Board
from dice import DiceStrategy
from entities import Player, Position
from observers import GameEventManager, GameEvent, EventType


class Game:
    """Main game class orchestrating the game (Single Responsibility Principle)."""
    
    def __init__(self, board: Board, players: List[Player], dice: DiceStrategy):
        """Initialize the game.
        
        Args:
            board: Game board
            players: List of players
            dice: Dice strategy
        """
        self.board = board
        self.players = players
        self.dice = dice
        self.current_player_index = 0
        self.winner: Optional[Player] = None
        self.game_over = False
        self.event_manager = GameEventManager()
    
    def attach_observer(self, observer) -> None:
        """Attach an observer to the game.
        
        Args:
            observer: Observer to attach
        """
        self.event_manager.attach(observer)
    
    def detach_observer(self, observer) -> None:
        """Detach an observer from the game.
        
        Args:
            observer: Observer to detach
        """
        self.event_manager.detach(observer)
    
    def start(self) -> None:
        """Start the game."""
        self.game_over = False
        self.winner = None
        
        # Notify game started
        event = GameEvent(
            event_type=EventType.GAME_STARTED,
            metadata={"num_players": len(self.players)}
        )
        self.event_manager.notify(event)
    
    def play_turn(self) -> Optional[Player]:
        """Play a turn for the current player.
        
        Returns:
            Winner if game is over, None otherwise
        """
        if self.game_over:
            return self.winner
        
        current_player = self.players[self.current_player_index]
        
        # Roll dice
        dice_value = self.dice.roll()
        event = GameEvent(
            event_type=EventType.DICE_ROLLED,
            player=current_player,
            dice_value=dice_value
        )
        self.event_manager.notify(event)
        
        # Calculate new position
        old_position = current_player.position
        new_position = self.board.move(old_position, dice_value)
        
        # Move player
        current_player.move_to(new_position)
        
        # Check for board piece (snake or ladder)
        board_piece = self.board.get_board_piece_at(new_position)
        event_type = EventType.PLAYER_MOVED
        
        if board_piece:
            if isinstance(board_piece, type(board_piece)) and hasattr(board_piece, 'get_piece_type'):
                piece_type = board_piece.get_piece_type()
                if piece_type == "Snake":
                    event_type = EventType.SNAKE_BITE
                elif piece_type == "Ladder":
                    event_type = EventType.LADDER_CLIMB
        
        # Notify move event
        event = GameEvent(
            event_type=event_type,
            player=current_player,
            old_position=old_position,
            new_position=new_position,
            dice_value=dice_value
        )
        self.event_manager.notify(event)
        
        # Check if player won
        if new_position.number >= self.board.total_cells:
            self.winner = current_player
            self.game_over = True
            
            event = GameEvent(
                event_type=EventType.PLAYER_WON,
                player=current_player
            )
            self.event_manager.notify(event)
            
            event = GameEvent(
                event_type=EventType.GAME_ENDED,
                player=current_player
            )
            self.event_manager.notify(event)
            
            return self.winner
        
        # Move to next player
        self.current_player_index = (self.current_player_index + 1) % len(self.players)
        
        return None
    
    def get_current_player(self) -> Player:
        """Get the current player.
        
        Returns:
            Current player
        """
        return self.players[self.current_player_index]
    
    def is_game_over(self) -> bool:
        """Check if game is over.
        
        Returns:
            True if game is over
        """
        return self.game_over
    
    def get_winner(self) -> Optional[Player]:
        """Get the winner of the game.
        
        Returns:
            Winner player or None
        """
        return self.winner

