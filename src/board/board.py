"""Game board implementation."""
from typing import List, Dict, Optional
from entities import BoardPiece, Snake, Ladder, Position


class Board:
    """Represents the game board (Single Responsibility Principle)."""
    
    def __init__(self, size: int = 10, snakes: List[Snake] = None, ladders: List[Ladder] = None):
        """Initialize the game board.
        
        Args:
            size: Board size (default 10x10 = 100 cells)
            snakes: List of snakes on the board
            ladders: List of ladders on the board
        """
        self.size = size
        self.total_cells = size * size
        self.snakes: List[Snake] = snakes if snakes is not None else []
        self.ladders: List[Ladder] = ladders if ladders is not None else []
        
        # Create position mapping for quick access
        self.position_map: Dict[int, Position] = self._create_position_map()
        
        # Create board pieces map for quick lookup
        self.board_pieces: Dict[int, BoardPiece] = self._create_board_pieces_map()
    
    def _create_position_map(self) -> Dict[int, Position]:
        """Create a mapping from cell number to Position object."""
        position_map = {}
        for row in range(self.size):
            for col in range(self.size):
                cell_number = self._calculate_cell_number(row, col)
                position_map[cell_number] = Position(row, col, cell_number)
        return position_map
    
    def _create_board_pieces_map(self) -> Dict[int, BoardPiece]:
        """Create a mapping of board pieces by their start positions."""
        board_pieces = {}
        for snake in self.snakes:
            board_pieces[snake.start.number] = snake
        for ladder in self.ladders:
            board_pieces[ladder.start.number] = ladder
        return board_pieces
    
    def _calculate_cell_number(self, row: int, col: int) -> int:
        """Calculate cell number from row and column.
        
        Board is arranged in zig-zag pattern:
        Row 9: 100 99 98 97 96 95 94 93 92 91
        Row 8:  81 82 83 84 85 86 87 88 89 90
        Row 7:  80 79 78 77 76 75 74 73 72 71
        ... and so on
        
        Args:
            row: Row index (0-9)
            col: Column index (0-9)
            
        Returns:
            Cell number (1-100)
        """
        cell_number = row * self.size
        
        if row % 2 == 0:
            # Even rows go left to right
            cell_number += col + 1
        else:
            # Odd rows go right to left
            cell_number += (self.size - col)
        
        return cell_number
    
    def get_position(self, number: int) -> Optional[Position]:
        """Get position by cell number.
        
        Args:
            number: Cell number
            
        Returns:
            Position object or None if invalid
        """
        return self.position_map.get(number)
    
    def move(self, current_position: Position, steps: int) -> Position:
        """Move from current position by given steps.
        
        Args:
            current_position: Current position
            steps: Number of steps to move
            
        Returns:
            New position after moving
        """
        new_number = current_position.number + steps
        
        # Check if player won
        if new_number >= self.total_cells:
            return self.position_map[self.total_cells]
        
        new_position = self.position_map[new_number]
        
        # Check if there's a board piece at this position
        board_piece = self.board_pieces.get(new_number)
        if board_piece:
            return board_piece.apply(new_position)
        
        return new_position
    
    def get_board_piece_at(self, position: Position) -> Optional[BoardPiece]:
        """Get board piece at a given position.
        
        Args:
            position: Position to check
            
        Returns:
            Board piece or None
        """
        return self.board_pieces.get(position.number)
    
    def __str__(self) -> str:
        return f"Board(size={self.size}x{self.size}, {len(self.snakes)} snakes, {len(self.ladders)} ladders)"

