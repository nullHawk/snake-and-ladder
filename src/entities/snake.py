"""Snake entity."""
from .board_piece import BoardPiece
from .position import Position


class Snake(BoardPiece):
    """Represents a snake on the game board."""
    
    def __init__(self, start: Position, end: Position):
        """Initialize a snake.
        
        Args:
            start: Head position (higher number)
            end: Tail position (lower number)
        """
        if start.number <= end.number:
            raise ValueError("Snake head must be at higher position than tail")
        super().__init__(start, end)
    
    def get_piece_type(self) -> str:
        """Returns the type as 'Snake'."""
        return "Snake"

