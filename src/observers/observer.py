"""Observer interface for game events."""
from abc import ABC, abstractmethod
from .game_event import GameEvent


class Observer(ABC):
    """Abstract observer interface for game events (Observer Pattern)."""
    
    @abstractmethod
    def update(self, event: GameEvent) -> None:
        """Handle a game event.
        
        Args:
            event: The game event that occurred
        """
        pass

