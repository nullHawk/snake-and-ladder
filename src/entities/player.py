"""Player entity."""
from dataclasses import dataclass, field
from .position import Position


@dataclass
class Player:
    """Represents a player in the game."""
    id: int
    name: str
    position: Position = field(default_factory=lambda: Position(0, 0, 1))
    
    def move_to(self, new_position: Position) -> Position:
        """Move player to a new position.
        
        Args:
            new_position: Target position
            
        Returns:
            The new position after moving
        """
        self.position = new_position
        return self.position
    
    def __str__(self) -> str:
        return f"{self.name} (at position {self.position.number})"

