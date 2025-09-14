"""Event manager for the observer pattern."""
from typing import List
from .observer import Observer
from .game_event import GameEvent


class GameEventManager:
    """Manages observers and notifies them of game events (Observer Pattern)."""
    
    def __init__(self):
        """Initialize event manager."""
        self._observers: List[Observer] = []
    
    def attach(self, observer: Observer) -> None:
        """Attach an observer.
        
        Args:
            observer: Observer to attach
        """
        if observer not in self._observers:
            self._observers.append(observer)
    
    def detach(self, observer: Observer) -> None:
        """Detach an observer.
        
        Args:
            observer: Observer to detach
        """
        if observer in self._observers:
            self._observers.remove(observer)
    
    def notify(self, event: GameEvent) -> None:
        """Notify all observers of an event.
        
        Args:
            event: The game event to notify
        """
        for observer in self._observers:
            observer.update(event)
    
    def clear(self) -> None:
        """Clear all observers."""
        self._observers.clear()

