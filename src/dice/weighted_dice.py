"""Weighted dice implementation."""
import random
from typing import List
from .dice_strategy import DiceStrategy


class WeightedDice(DiceStrategy):
    """Weighted dice with custom probabilities."""
    
    def __init__(self, weights: List[float], seed: int = None):
        """Initialize weighted dice.
        
        Args:
            weights: List of weights for each face (1-indexed)
            seed: Random seed for reproducibility
            
        Raises:
            ValueError: If weights list doesn't have 6 elements
        """
        if len(weights) != 6:
            raise ValueError("Weighted dice must have exactly 6 weights")
        
        self.weights = weights
        self.seed = seed
        if seed is not None:
            random.seed(seed)
    
    def roll(self) -> int:
        """Roll the dice with weighted probabilities.
        
        Returns:
            Random integer between 1 and 6 based on weights
        """
        # Normalize weights
        total = sum(self.weights)
        normalized_weights = [w / total for w in self.weights]
        
        return random.choices(range(1, 7), weights=normalized_weights)[0]
    
    def get_max_value(self) -> int:
        """Get maximum value (6)."""
        return 6
    
    def __str__(self) -> str:
        return f"WeightedDice(weights={self.weights})"

