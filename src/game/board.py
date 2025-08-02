"""
Chess board representation and operations.
"""
from typing import Optional, List, Tuple, TYPE_CHECKING
import numpy as np

if TYPE_CHECKING:
    from .pieces import Piece

class Board:
    """
    Represents a chess board and handles board-related operations.
    The board is represented as an 8x8 numpy array where:
    - Empty squares are None
    - Pieces are represented by Piece objects
    """
    
    def __init__(self):
        """Initialize an empty chess board."""
        self.squares = np.full((8, 8), None)  # 8x8 board of None values
        self.move_history: List[Tuple[Tuple[int, int], Tuple[int, int]]] = []
        
    def is_valid_position(self, row: int, col: int) -> bool:
        """Check if a position is within the board boundaries."""
        return 0 <= row < 8 and 0 <= col < 8
    
    def get_piece(self, row: int, col: int) -> Optional['Piece']:
        """Get the piece at the specified position."""
        if not self.is_valid_position(row, col):
            raise ValueError(f"Invalid position: ({row}, {col})")
        return self.squares[row][col]
    
    def place_piece(self, piece: 'Piece', row: int, col: int) -> None:
        """Place a piece at the specified position."""
        if not self.is_valid_position(row, col):
            raise ValueError(f"Invalid position: ({row}, {col})")
        self.squares[row][col] = piece
        piece.position = (row, col)
    
    def remove_piece(self, row: int, col: int) -> Optional['Piece']:
        """Remove and return the piece at the specified position."""
        if not self.is_valid_position(row, col):
            raise ValueError(f"Invalid position: ({row}, {col})")
        piece = self.squares[row][col]
        self.squares[row][col] = None
        if piece:
            piece.position = None
        return piece
    
    def move_piece(self, from_pos: Tuple[int, int], to_pos: Tuple[int, int]) -> None:
        """Move a piece from one position to another."""
        from_row, from_col = from_pos
        to_row, to_col = to_pos
        
        if not (self.is_valid_position(from_row, from_col) and 
                self.is_valid_position(to_row, to_col)):
            raise ValueError("Invalid position")
        
        piece = self.get_piece(from_row, from_col)
        if piece is None:
            raise ValueError("No piece at source position")
        
        # Remove piece from original position and place at new position
        self.remove_piece(from_row, from_col)
        self.place_piece(piece, to_row, to_col)
        
        # Record the move
        self.move_history.append((from_pos, to_pos))
    
    def clear(self) -> None:
        """Clear the board of all pieces."""
        self.squares.fill(None)
        self.move_history.clear()
    
    def setup_initial_position(self) -> None:
        """Set up the initial chess position."""
        from .pieces import Rook, Knight, Bishop, Queen, King, Pawn
        
        # Place white pieces
        self.place_piece(Rook('white'), 7, 0)
        self.place_piece(Knight('white'), 7, 1)
        self.place_piece(Bishop('white'), 7, 2)
        self.place_piece(Queen('white'), 7, 3)
        self.place_piece(King('white'), 7, 4)
        self.place_piece(Bishop('white'), 7, 5)
        self.place_piece(Knight('white'), 7, 6)
        self.place_piece(Rook('white'), 7, 7)
        
        # Place white pawns
        for col in range(8):
            self.place_piece(Pawn('white'), 6, col)
        
        # Place black pieces
        self.place_piece(Rook('black'), 0, 0)
        self.place_piece(Knight('black'), 0, 1)
        self.place_piece(Bishop('black'), 0, 2)
        self.place_piece(Queen('black'), 0, 3)
        self.place_piece(King('black'), 0, 4)
        self.place_piece(Bishop('black'), 0, 5)
        self.place_piece(Knight('black'), 0, 6)
        self.place_piece(Rook('black'), 0, 7)
        
        # Place black pawns
        for col in range(8):
            self.place_piece(Pawn('black'), 1, col)