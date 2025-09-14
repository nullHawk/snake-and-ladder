"""Abstract base class for board pieces (Snakes and Ladders)."""
from abc import ABC, abstractmethod
from typing import Optional
from .position import Position


class BoardPiece(ABC):
    """Abstract base class for board pieces like snakes and ladders."""
    
    def __init__(self, start: Position, end: Position):
        """Initialize board piece with start and end positions.
        
        Args:
            start: Starting position
            end: Ending position
        """
        self.start = start
        self.end = end
    
    @abstractmethod
    def get_piece_type(self) -> str:
        """Returns the type of the board piece."""
        pass
    
    def apply(self, position: Position) -> Optional[Position]:
        """Apply the board piece effect to a position.
        
        Args:
            position: Current position
            
        Returns:
            New position after applying the board piece, or None if not applicable
        """
        if position.number == self.start.number:
            return self.end
        return None
    
    def __str__(self) -> str:
        return f"{self.get_piece_type()}({self.start.number} -> {self.end.number})"

