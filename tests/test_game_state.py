"""
Tests for game state management.
"""
import pytest
from src.game.game_state import GameState
from src.game.pieces import Pawn

def test_game_initialization():
    """Test game state initialization."""
    game = GameState()
    assert game.current_turn == 'white'
    assert not game.game_over
    assert game.winner is None
    assert not game.in_check

def test_turn_switching():
    """Test switching turns between players."""
    game = GameState()
    assert game.current_turn == 'white'
    
    game.switch_turn()
    assert game.current_turn == 'black'
    
    game.switch_turn()
    assert game.current_turn == 'white'

def test_valid_moves():
    """Test move validation."""
    game = GameState()
    
    # Test moving a white pawn forward
    assert game.is_valid_move((6, 0), (5, 0))  # Valid white pawn move
    assert not game.is_valid_move((1, 0), (2, 0))  # Invalid - black's pawn on white's turn
    
    # Make a move and test black's turn
    game.make_move((6, 0), (5, 0))
    assert game.current_turn == 'black'
    assert game.is_valid_move((1, 0), (2, 0))  # Now valid - black's turn
    assert not game.is_valid_move((6, 1), (5, 1))  # Invalid - white's pawn on black's turn

def test_making_moves():
    """Test making moves and updating game state."""
    game = GameState()
    
    # Make a valid move
    assert game.make_move((6, 0), (5, 0))
    assert game.board.get_piece(5, 0) is not None
    assert game.board.get_piece(6, 0) is None
    assert game.current_turn == 'black'
    
    # Try an invalid move
    assert not game.make_move((6, 1), (5, 1))  # Invalid - not white's turn
    assert game.current_turn == 'black'  # Turn shouldn't change after invalid move

def test_get_valid_moves():
    """Test getting valid moves for a piece."""
    game = GameState()
    
    # Test white pawn's valid moves
    moves = game.get_valid_moves((6, 0))
    assert (5, 0) in moves  # One square forward
    assert (4, 0) in moves  # Two squares forward (initial position)
    
    # Test invalid position
    assert len(game.get_valid_moves((4, 4))) == 0  # Empty square
    
    # Test wrong color
    assert len(game.get_valid_moves((1, 0))) == 0  # Black pawn on white's turn