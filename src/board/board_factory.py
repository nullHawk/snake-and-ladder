"""Factory for creating game boards (Factory Pattern)."""
from typing import List
from entities import Snake, Ladder, Position
from board.board import Board


class BoardFactory:
    """Factory for creating game boards with different configurations."""
    
    @staticmethod
    def create_default_board(size: int = 10) -> Board:
        """Create a default board with standard snake and ladder positions.
        
        Args:
            size: Board size (default 10x10)
            
        Returns:
            Board with standard configuration
        """
        snakes = BoardFactory._create_default_snakes(size)
        ladders = BoardFactory._create_default_ladders(size)
        
        return Board(size=size, snakes=snakes, ladders=ladders)
    
    @staticmethod
    def create_custom_board(size: int, snakes: List[Snake], ladders: List[Ladder]) -> Board:
        """Create a custom board with specified snakes and ladders.
        
        Args:
            size: Board size
            snakes: List of snakes
            ladders: List of ladders
            
        Returns:
            Board with custom configuration
        """
        return Board(size=size, snakes=snakes, ladders=ladders)
    
    @staticmethod
    def _create_default_snakes(size: int) -> List[Snake]:
        """Create default snake positions."""
        snakes = []
        total_cells = size * size
        
        # Create snakes
        snake_positions = [
            (99, 1),  # Snake from 99 to 1
            (95, 8),  # Snake from 95 to 8
            (87, 24), # Snake from 87 to 24
            (62, 19), # Snake from 62 to 19
            (56, 3),  # Snake from 56 to 3
            (48, 11), # Snake from 48 to 11
            (32, 7),  # Snake from 32 to 7
        ]
        
        # Simple position creation (assuming standard 10x10 board for demo)
        # In production, you'd calculate actual row/col from position number
        for start, end in snake_positions:
            if start < total_cells and end < total_cells:
                start_pos = Position(0, 0, start)
                end_pos = Position(0, 0, end)
                snakes.append(Snake(start_pos, end_pos))
        
        return snakes
    
    @staticmethod
    def _create_default_ladders(size: int) -> List[Ladder]:
        """Create default ladder positions."""
        ladders = []
        total_cells = size * size
        
        # Create ladders
        ladder_positions = [
            (1, 38),  # Ladder from 1 to 38
            (4, 14),  # Ladder from 4 to 14
            (9, 31),  # Ladder from 9 to 31
            (21, 42), # Ladder from 21 to 42
            (28, 84), # Ladder from 28 to 84
            (51, 67), # Ladder from 51 to 67
            (71, 91), # Ladder from 71 to 91
        ]
        
        for start, end in ladder_positions:
            if start < total_cells and end < total_cells:
                start_pos = Position(0, 0, start)
                end_pos = Position(0, 0, end)
                ladders.append(Ladder(start_pos, end_pos))
        
        return ladders
    
    @staticmethod
    def create_compact_board() -> Board:
        """Create a smaller board for quick games.
        
        Returns:
            6x6 board with fewer snakes and ladders
        """
        snakes = []
        ladders = []
        
        # Sample positions for 6x6 board (36 cells)
        snake_positions = [(32, 5), (24, 8)]
        ladder_positions = [(2, 15), (6, 18)]
        
        for start, end in snake_positions:
            start_pos = Position(0, 0, start)
            end_pos = Position(0, 0, end)
            snakes.append(Snake(start_pos, end_pos))
        
        for start, end in ladder_positions:
            start_pos = Position(0, 0, start)
            end_pos = Position(0, 0, end)
            ladders.append(Ladder(start_pos, end_pos))
        
        return Board(size=6, snakes=snakes, ladders=ladders)

