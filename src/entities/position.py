"""Position entity representing a location on the board."""
from dataclasses import dataclass


@dataclass
class Position:
    """Represents a position on the game board."""
    row: int
    col: int
    number: int  # Position number on the board

    def __str__(self) -> str:
        return f"Position({self.number}, row={self.row}, col={self.col})"
    
    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Position):
            return False
        return self.number == other.number
    
    def __hash__(self) -> int:
        return hash(self.number)

