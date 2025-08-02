"""
Chess piece classes and their movement rules.
"""
from typing import List, Tuple, Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .board import Board

class Piece:
    """Base class for all chess pieces."""
    
    def __init__(self, color: str, position: Optional[Tuple[int, int]] = None):
        """
        Initialize a chess piece.
        
        Args:
            color: The piece color ('white' or 'black')
            position: The piece's position as (row, col), or None if not on board
        """
        if color not in ['white', 'black']:
            raise ValueError("Color must be 'white' or 'black'")
        self.color = color
        self.position = position
        
    def get_possible_moves(self, board: 'Board') -> List[Tuple[int, int]]:
        """
        Get all possible moves for this piece on the current board.
        Must be implemented by each piece type.
        
        Args:
            board: The current game board
            
        Returns:
            List of valid move positions as (row, col) tuples
        """
        raise NotImplementedError("Subclasses must implement get_possible_moves")
    
    def is_valid_move(self, board: 'Board', to_pos: Tuple[int, int]) -> bool:
        """
        Check if moving to the target position is valid.
        
        Args:
            board: The current game board
            to_pos: The target position as (row, col)
            
        Returns:
            True if the move is valid, False otherwise
        """
        if not board.is_valid_position(*to_pos):
            return False
            
        # Check if target square has a piece of the same color
        target_piece = board.get_piece(*to_pos)
        if target_piece and target_piece.color == self.color:
            return False
            
        return to_pos in self.get_possible_moves(board)

class Pawn(Piece):
    """Represents a pawn chess piece."""
    
    def get_possible_moves(self, board: 'Board') -> List[Tuple[int, int]]:
        if not self.position:
            return []
            
        moves = []
        row, col = self.position
        direction = -1 if self.color == 'white' else 1  # White moves up, black moves down
        
        # Forward move
        new_row = row + direction
        if board.is_valid_position(new_row, col) and not board.get_piece(new_row, col):
            moves.append((new_row, col))
            
            # Initial two-square move
            if ((self.color == 'white' and row == 6) or  # White pawns start at row 6
                (self.color == 'black' and row == 1)):   # Black pawns start at row 1
                new_row = row + 2 * direction
                if not board.get_piece(new_row, col):
                    moves.append((new_row, col))
        
        # Capture moves
        for new_col in [col - 1, col + 1]:
            if board.is_valid_position(row + direction, new_col):
                piece = board.get_piece(row + direction, new_col)
                if piece and piece.color != self.color:
                    moves.append((row + direction, new_col))
        
        return moves

class Rook(Piece):
    """Represents a rook chess piece."""
    
    def get_possible_moves(self, board: 'Board') -> List[Tuple[int, int]]:
        if not self.position:
            return []
            
        moves = []
        row, col = self.position
        
        # Check all four directions (up, down, left, right)
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        for d_row, d_col in directions:
            new_row, new_col = row + d_row, col + d_col
            while board.is_valid_position(new_row, new_col):
                piece = board.get_piece(new_row, new_col)
                if piece is None:
                    moves.append((new_row, new_col))
                elif piece.color != self.color:
                    moves.append((new_row, new_col))
                    break
                else:
                    break
                new_row += d_row
                new_col += d_col
        
        return moves

class Knight(Piece):
    """Represents a knight chess piece."""
    
    def get_possible_moves(self, board: 'Board') -> List[Tuple[int, int]]:
        if not self.position:
            return []
            
        moves = []
        row, col = self.position
        
        # All possible L-shaped moves
        knight_moves = [
            (-2, -1), (-2, 1),  # Up 2, left/right 1
            (-1, -2), (-1, 2),  # Up 1, left/right 2
            (1, -2), (1, 2),    # Down 1, left/right 2
            (2, -1), (2, 1)     # Down 2, left/right 1
        ]
        
        for d_row, d_col in knight_moves:
            new_row, new_col = row + d_row, col + d_col
            if board.is_valid_position(new_row, new_col):
                piece = board.get_piece(new_row, new_col)
                if piece is None or piece.color != self.color:
                    moves.append((new_row, new_col))
        
        return moves

class Bishop(Piece):
    """Represents a bishop chess piece."""
    
    def get_possible_moves(self, board: 'Board') -> List[Tuple[int, int]]:
        if not self.position:
            return []
            
        moves = []
        row, col = self.position
        
        # Check all four diagonal directions
        directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        
        for d_row, d_col in directions:
            new_row, new_col = row + d_row, col + d_col
            while board.is_valid_position(new_row, new_col):
                piece = board.get_piece(new_row, new_col)
                if piece is None:
                    moves.append((new_row, new_col))
                elif piece.color != self.color:
                    moves.append((new_row, new_col))
                    break
                else:
                    break
                new_row += d_row
                new_col += d_col
        
        return moves

class Queen(Piece):
    """Represents a queen chess piece."""
    
    def get_possible_moves(self, board: 'Board') -> List[Tuple[int, int]]:
        if not self.position:
            return []
            
        moves = []
        row, col = self.position
        
        # Combine rook and bishop moves (straight and diagonal)
        directions = [
            (0, 1), (0, -1), (1, 0), (-1, 0),  # Rook moves
            (1, 1), (1, -1), (-1, 1), (-1, -1)  # Bishop moves
        ]
        
        for d_row, d_col in directions:
            new_row, new_col = row + d_row, col + d_col
            while board.is_valid_position(new_row, new_col):
                piece = board.get_piece(new_row, new_col)
                if piece is None:
                    moves.append((new_row, new_col))
                elif piece.color != self.color:
                    moves.append((new_row, new_col))
                    break
                else:
                    break
                new_row += d_row
                new_col += d_col
        
        return moves

class King(Piece):
    """Represents a king chess piece."""
    
    def get_possible_moves(self, board: 'Board') -> List[Tuple[int, int]]:
        if not self.position:
            return []
            
        moves = []
        row, col = self.position
        
        # Check all eight surrounding squares
        directions = [
            (-1, -1), (-1, 0), (-1, 1),
            (0, -1),           (0, 1),
            (1, -1),  (1, 0),  (1, 1)
        ]
        
        for d_row, d_col in directions:
            new_row, new_col = row + d_row, col + d_col
            if board.is_valid_position(new_row, new_col):
                piece = board.get_piece(new_row, new_col)
                if piece is None or piece.color != self.color:
                    moves.append((new_row, new_col))
        
        # TODO: Add castling moves
        
        return moves