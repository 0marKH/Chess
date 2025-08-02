"""
Tests for the chess board functionality.
"""
import pytest
from src.game.board import Board
from src.game.pieces import Pawn, Rook, Knight, Bishop, Queen, King

def test_board_initialization():
    """Test that a new board is properly initialized."""
    board = Board()
    assert board is not None
    assert board.squares.shape == (8, 8)
    assert board.move_history == []

def test_initial_position():
    """Test that the initial chess position is set up correctly."""
    board = Board()
    board.setup_initial_position()
    
    # Test white pieces
    assert isinstance(board.get_piece(7, 0), Rook)
    assert isinstance(board.get_piece(7, 1), Knight)
    assert isinstance(board.get_piece(7, 2), Bishop)
    assert isinstance(board.get_piece(7, 3), Queen)
    assert isinstance(board.get_piece(7, 4), King)
    assert isinstance(board.get_piece(7, 5), Bishop)
    assert isinstance(board.get_piece(7, 6), Knight)
    assert isinstance(board.get_piece(7, 7), Rook)
    
    # Test white pawns
    for col in range(8):
        assert isinstance(board.get_piece(6, col), Pawn)
        assert board.get_piece(6, col).color == 'white'
    
    # Test black pieces
    assert isinstance(board.get_piece(0, 0), Rook)
    assert isinstance(board.get_piece(0, 1), Knight)
    assert isinstance(board.get_piece(0, 2), Bishop)
    assert isinstance(board.get_piece(0, 3), Queen)
    assert isinstance(board.get_piece(0, 4), King)
    assert isinstance(board.get_piece(0, 5), Bishop)
    assert isinstance(board.get_piece(0, 6), Knight)
    assert isinstance(board.get_piece(0, 7), Rook)
    
    # Test black pawns
    for col in range(8):
        assert isinstance(board.get_piece(1, col), Pawn)
        assert board.get_piece(1, col).color == 'black'

def test_piece_placement():
    """Test placing and removing pieces."""
    board = Board()
    pawn = Pawn('white')
    
    # Test placing a piece
    board.place_piece(pawn, 3, 3)
    assert board.get_piece(3, 3) is pawn
    assert pawn.position == (3, 3)
    
    # Test removing a piece
    removed_piece = board.remove_piece(3, 3)
    assert removed_piece is pawn
    assert board.get_piece(3, 3) is None
    assert pawn.position is None

def test_invalid_positions():
    """Test handling of invalid board positions."""
    board = Board()
    pawn = Pawn('white')
    
    # Test invalid placements
    with pytest.raises(ValueError):
        board.place_piece(pawn, 8, 0)
    with pytest.raises(ValueError):
        board.place_piece(pawn, 0, 8)
    with pytest.raises(ValueError):
        board.place_piece(pawn, -1, 0)
    
    # Test invalid retrievals
    with pytest.raises(ValueError):
        board.get_piece(8, 0)
    with pytest.raises(ValueError):
        board.get_piece(0, 8)
    with pytest.raises(ValueError):
        board.get_piece(-1, 0)

def test_move_piece():
    """Test moving pieces on the board."""
    board = Board()
    pawn = Pawn('white')
    
    # Place and move a piece
    board.place_piece(pawn, 6, 0)
    board.move_piece((6, 0), (5, 0))
    
    assert board.get_piece(6, 0) is None
    assert board.get_piece(5, 0) is pawn
    assert pawn.position == (5, 0)
    assert len(board.move_history) == 1
    assert board.move_history[0] == ((6, 0), (5, 0))

def test_clear_board():
    """Test clearing the board."""
    board = Board()
    board.setup_initial_position()
    board.clear()
    
    # Check that all squares are empty
    for row in range(8):
        for col in range(8):
            assert board.get_piece(row, col) is None
    
    # Check that move history is cleared
    assert len(board.move_history) == 0