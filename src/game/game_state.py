"""
Game state management for the chess game.
"""
from typing import Optional, List, Tuple
from .board import Board
from .pieces import Piece, King

class GameState:
    """Manages the state of a chess game."""
    
    def __init__(self):
        """Initialize a new chess game."""
        self.board = Board()
        self.current_turn = 'white'
        self.game_over = False
        self.winner = None
        self.in_check = False
        self.captured = {'white': [], 'black': []}  # Track captured pieces
        self.board.setup_initial_position()
    
    def switch_turn(self) -> None:
        """Switch the current turn between white and black."""
        self.current_turn = 'black' if self.current_turn == 'white' else 'white'
    
    def is_valid_move(self, from_pos: Tuple[int, int], to_pos: Tuple[int, int]) -> bool:
        """
        Check if a move is valid considering the current game state.
        
        Args:
            from_pos: Starting position (row, col)
            to_pos: Target position (row, col)
            
        Returns:
            bool: True if the move is valid, False otherwise
        """
        piece = self.board.get_piece(*from_pos)
        
        # Basic checks
        if piece is None:
            return False
        if piece.color != self.current_turn:
            return False
        
        # Restrict to king moves if in check
        if self.in_check and piece.__class__.__name__ != 'King':
            return False

        # Check if the move is valid for the piece
        if not piece.is_valid_move(self.board, to_pos):
            return False
            
        return True
    
    def make_move(self, from_pos: Tuple[int, int], to_pos: Tuple[int, int], promotion: str = None) -> bool:
        """
        Attempt to make a move.
        
        Args:
            from_pos: Starting position (row, col)
            to_pos: Target position (row, col)
            
        Returns:
            bool: True if the move was successful, False otherwise
        """
        if not self.is_valid_move(from_pos, to_pos):
            return False
        # Capture logic
        target_piece = self.board.get_piece(*to_pos)
        if target_piece:
            self.captured[target_piece.color].append(target_piece)
            if target_piece.__class__.__name__ == 'King':
                self.game_over = True
                self.winner = self.current_turn
        # Pawn promotion
        piece = self.board.get_piece(*from_pos)
        is_pawn = piece and piece.__class__.__name__ == 'Pawn'
        if is_pawn and ((piece.color == 'white' and to_pos[0] == 0) or (piece.color == 'black' and to_pos[0] == 7)):
            # Remove pawn
            self.board.remove_piece(*from_pos)
            # Promote to chosen piece (default Queen)
            from .pieces import Queen, Rook, Bishop, Knight
            promote_map = {'Queen': Queen, 'Rook': Rook, 'Bishop': Bishop, 'Knight': Knight}
            promote_cls = promote_map.get(promotion, Queen)
            promoted = promote_cls(piece.color)
            self.board.place_piece(promoted, *to_pos)
        else:
            self.board.move_piece(from_pos, to_pos)
        self.switch_turn()
        self._update_game_state()
        return True
    
    def _update_game_state(self) -> None:
        """Update the game state after a move."""
        # Check for king presence
        kings = {'white': False, 'black': False}
        for row in range(8):
            for col in range(8):
                piece = self.board.get_piece(row, col)
                if piece and piece.__class__.__name__ == 'King':
                    kings[piece.color] = True
        if not kings['white']:
            self.game_over = True
            self.winner = 'black'
        elif not kings['black']:
            self.game_over = True
            self.winner = 'white'
        # Check/checkmate logic (simple: only allow king moves if in check)
        self.in_check = self._is_in_check(self.current_turn)
        if self.in_check:
            # Only allow king moves
            pass  # Restriction handled in is_valid_move
        # TODO: Add full checkmate detection
    
    def get_valid_moves(self, position: Tuple[int, int]) -> List[Tuple[int, int]]:
        """
        Get all valid moves for a piece at the given position.
        
        Args:
            position: The position to check (row, col)
            
        Returns:
            List of valid move positions
        """
        piece = self.board.get_piece(*position)
        if piece is None or piece.color != self.current_turn:
            return []
            
        return piece.get_possible_moves(self.board)
    
    def is_game_over(self) -> bool:
        """Check if the game is over."""
        return self.game_over

    def _is_in_check(self, color: str) -> bool:
        # Find king position
        king_pos = None
        for row in range(8):
            for col in range(8):
                piece = self.board.get_piece(row, col)
                if piece and piece.__class__.__name__ == 'King' and piece.color == color:
                    king_pos = (row, col)
        if not king_pos:
            return False
        # Check if any enemy piece can move to king's position
        for row in range(8):
            for col in range(8):
                piece = self.board.get_piece(row, col)
                if piece and piece.color != color:
                    if king_pos in piece.get_possible_moves(self.board):
                        return True
        return False