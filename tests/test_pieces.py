"""
Tests for chess piece functionality.
"""
import pytest
from src.game.board import Board
from src.game.pieces import Pawn, Rook, Knight, Bishop, Queen, King

def test_piece_initialization():
    """Test basic piece initialization."""
    pawn = Pawn('white')
    assert pawn.color == 'white'
    assert pawn.position is None
    
    with pytest.raises(ValueError):
        Pawn('invalid_color')

def test_pawn_moves():
    """Test pawn movement rules."""
    board = Board()
    white_pawn = Pawn('white')
    black_pawn = Pawn('black')
    
    # Test initial white pawn moves
    board.place_piece(white_pawn, 6, 3)
    moves = white_pawn.get_possible_moves(board)
    assert (5, 3) in moves  # One square forward
    assert (4, 3) in moves  # Two squares forward
    assert len(moves) == 2
    
    # Test initial black pawn moves
    board.place_piece(black_pawn, 1, 3)
    moves = black_pawn.get_possible_moves(board)
    assert (2, 3) in moves  # One square forward
    assert (3, 3) in moves  # Two squares forward
    assert len(moves) == 2
    
    # Test pawn capture moves
    enemy_piece = Pawn('black')
    board.place_piece(enemy_piece, 5, 4)
    moves = white_pawn.get_possible_moves(board)
    assert (5, 4) in moves  # Diagonal capture
    
def test_rook_moves():
    """Test rook movement rules."""
    board = Board()
    rook = Rook('white')
    board.place_piece(rook, 4, 4)
    
    moves = rook.get_possible_moves(board)
    
    # Check horizontal and vertical moves
    for i in range(8):
        if i != 4:
            assert (4, i) in moves  # Horizontal moves
            assert (i, 4) in moves  # Vertical moves
    
    # Test blocking by friendly piece
    friendly_piece = Pawn('white')
    board.place_piece(friendly_piece, 4, 5)
    moves = rook.get_possible_moves(board)
    assert (4, 5) not in moves
    
    # Test capturing enemy piece
    enemy_piece = Pawn('black')
    board.place_piece(enemy_piece, 4, 3)
    moves = rook.get_possible_moves(board)
    assert (4, 3) in moves

def test_knight_moves():
    """Test knight movement rules."""
    board = Board()
    knight = Knight('white')
    board.place_piece(knight, 4, 4)
    
    moves = knight.get_possible_moves(board)
    
    # All possible L-shaped moves from center
    expected_moves = [
        (2, 3), (2, 5),  # Up 2, left/right 1
        (3, 2), (3, 6),  # Up 1, left/right 2
        (5, 2), (5, 6),  # Down 1, left/right 2
        (6, 3), (6, 5)   # Down 2, left/right 1
    ]
    
    for move in expected_moves:
        assert move in moves
    assert len(moves) == 8

def test_bishop_moves():
    """Test bishop movement rules."""
    board = Board()
    bishop = Bishop('white')
    board.place_piece(bishop, 4, 4)
    
    moves = bishop.get_possible_moves(board)
    
    # Test diagonal moves
    for i in range(1, 4):
        assert (4 + i, 4 + i) in moves  # Down-right
        assert (4 + i, 4 - i) in moves  # Down-left
        assert (4 - i, 4 + i) in moves  # Up-right
        assert (4 - i, 4 - i) in moves  # Up-left

def test_queen_moves():
    """Test queen movement rules."""
    board = Board()
    queen = Queen('white')
    board.place_piece(queen, 4, 4)
    
    moves = queen.get_possible_moves(board)
    
    # Should combine rook and bishop moves
    rook = Rook('white')
    bishop = Bishop('white')
    board.place_piece(rook, 4, 4)
    board.place_piece(bishop, 4, 4)
    
    rook_moves = rook.get_possible_moves(board)
    bishop_moves = bishop.get_possible_moves(board)
    
    for move in rook_moves:
        assert move in moves
    for move in bishop_moves:
        assert move in moves

def test_king_moves():
    """Test king movement rules."""
    board = Board()
    king = King('white')
    board.place_piece(king, 4, 4)
    
    moves = king.get_possible_moves(board)
    
    # Test all eight surrounding squares
    expected_moves = [
        (3, 3), (3, 4), (3, 5),
        (4, 3),         (4, 5),
        (5, 3), (5, 4), (5, 5)
    ]
    
    for move in expected_moves:
        assert move in moves
    assert len(moves) == 8  # Without castling