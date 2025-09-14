"""Console observer for displaying game events."""
from typing import List
from observers.observer import Observer
from observers.game_event import GameEvent, EventType


class ConsoleObserver(Observer):
    """Console observer that prints game events to console."""
    
    def __init__(self, verbose: bool = True):
        """Initialize console observer.
        
        Args:
            verbose: If True, print detailed information
        """
        self.verbose = verbose
        self.events: List[GameEvent] = []
    
    def update(self, event: GameEvent) -> None:
        """Handle and display game event.
        
        Args:
            event: The game event
        """
        self.events.append(event)
        
        if event.event_type == EventType.GAME_STARTED:
            print(f"\n{'='*50}")
            print("Game Started!")
            print(f"{'='*50}\n")
        
        elif event.event_type == EventType.DICE_ROLLED:
            print(f"{event.player.name} rolled: {event.dice_value}")
        
        elif event.event_type == EventType.PLAYER_MOVED:
            print(f"{event.player.name} moved from {event.old_position.number} to {event.new_position.number}")
        
        elif event.event_type == EventType.SNAKE_BITE:
            print(f"🐍 {event.player.name} got bitten by a snake! Fell to position {event.new_position.number}")
        
        elif event.event_type == EventType.LADDER_CLIMB:
            print(f"🪜 {event.player.name} climbed a ladder! Moved to position {event.new_position.number}")
        
        elif event.event_type == EventType.PLAYER_WON:
            print(f"\n{'🎉'*25}")
            print(f"🎉 {event.player.name} WINS! 🎉")
            print(f"{'🎉'*25}\n")
        
        elif event.event_type == EventType.GAME_ENDED:
            print(f"Game Ended! Winner: {event.player.name if event.player else 'None'}")
    
    def get_events(self) -> List[GameEvent]:
        """Get all recorded events.
        
        Returns:
            List of game events
        """
        return self.events

