"""Game event classes."""
from dataclasses import dataclass
from enum import Enum
from typing import Any, Dict, Optional
from entities.player import Player
from entities.position import Position


class EventType(Enum):
    """Types of game events."""
    PLAYER_MOVED = "player_moved"
    PLAYER_WON = "player_won"
    SNAKE_BITE = "snake_bite"
    LADDER_CLIMB = "ladder_climb"
    GAME_STARTED = "game_started"
    GAME_ENDED = "game_ended"
    DICE_ROLLED = "dice_rolled"


@dataclass
class GameEvent:
    """Represents a game event."""
    event_type: EventType
    player: Optional[Player] = None
    old_position: Optional[Position] = None
    new_position: Optional[Position] = None
    dice_value: Optional[int] = None
    metadata: Dict[str, Any] = None
    
    def __post_init__(self):
        """Initialize metadata if not provided."""
        if self.metadata is None:
            self.metadata = {}
    
    def __str__(self) -> str:
        result = f"{self.event_type.value}"
        if self.player:
            result += f" - Player: {self.player.name}"
        if self.old_position and self.new_position:
            result += f" - {self.old_position.number} -> {self.new_position.number}"
        if self.dice_value:
            result += f" - Dice: {self.dice_value}"
        return result

