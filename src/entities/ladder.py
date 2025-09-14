"""Ladder entity."""
from .board_piece import BoardPiece
from .position import Position


class Ladder(BoardPiece):
    """Represents a ladder on the game board."""
    
    def __init__(self, start: Position, end: Position):
        """Initialize a ladder.
        
        Args:
            start: Bottom position (lower number)
            end: Top position (higher number)
        """
        if start.number >= end.number:
            raise ValueError("Ladder top must be at higher position than bottom")
        super().__init__(start, end)
    
    def get_piece_type(self) -> str:
        """Returns the type as 'Ladder'."""
        return "Ladder"

