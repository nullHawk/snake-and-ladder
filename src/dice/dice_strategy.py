"""Strategy interface for dice rolling."""
from abc import ABC, abstractmethod


class DiceStrategy(ABC):
    """Abstract base class for dice rolling strategies (Strategy Pattern)."""
    
    @abstractmethod
    def roll(self) -> int:
        """Roll the dice and return the result.
        
        Returns:
            The dice roll result (typically 1-6)
        """
        pass
    
    @abstractmethod
    def get_max_value(self) -> int:
        """Get the maximum possible value of the dice.
        
        Returns:
            Maximum dice value
        """
        pass

