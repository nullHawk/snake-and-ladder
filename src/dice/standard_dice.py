"""Standard six-sided dice implementation."""
import random
from .dice_strategy import DiceStrategy


class StandardDice(DiceStrategy):
    """Standard six-sided fair dice."""
    
    def __init__(self, seed: int = None):
        """Initialize standard dice.
        
        Args:
            seed: Random seed for reproducibility
        """
        self.seed = seed
        if seed is not None:
            random.seed(seed)
    
    def roll(self) -> int:
        """Roll the dice and return a value between 1 and 6.
        
        Returns:
            Random integer between 1 and 6
        """
        return random.randint(1, 6)
    
    def get_max_value(self) -> int:
        """Get maximum value (6)."""
        return 6
    
    def __str__(self) -> str:
        return "StandardDice"

