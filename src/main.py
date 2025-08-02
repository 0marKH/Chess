"""
Main entry point for the chess game.
"""
from game.game_state import GameState

def print_board(game_state):
    """Print the current board state."""
    piece_symbols = {
        'Pawn': {'white': '♙', 'black': '♟'},
        'Rook': {'white': '♖', 'black': '♜'},
        'Knight': {'white': '♘', 'black': '♞'},
        'Bishop': {'white': '♗', 'black': '♝'},
        'Queen': {'white': '♕', 'black': '♛'},
        'King': {'white': '♔', 'black': '♚'}
    }
    
    print("\n  a b c d e f g h")
    print("  ---------------")
    for row in range(8):
        print(f"{8-row}|", end=" ")
        for col in range(8):
            piece = game_state.board.get_piece(row, col)
            if piece is None:
                print(".", end=" ")
            else:
                symbol = piece_symbols[piece.__class__.__name__][piece.color]
                print(symbol, end=" ")
        print(f"|{8-row}")
    print("  ---------------")
    print("  a b c d e f g h\n")

def get_move_input():
    """Get move input from the user."""
    move = input(f"Enter move (e.g. 'e2 e4'): ")
    try:
        from_square, to_square = move.split()
        # Convert chess notation to array indices
        from_col = ord(from_square[0].lower()) - ord('a')
        from_row = 8 - int(from_square[1])
        to_col = ord(to_square[0].lower()) - ord('a')
        to_row = 8 - int(to_square[1])
        return (from_row, from_col), (to_row, to_col)
    except:
        return None

def main():
    """Main game loop."""
    game = GameState()
    
    print("Welcome to Chess!")
    print("Enter moves in the format: 'e2 e4'")
    print("Type 'quit' to exit")
    
    while not game.is_game_over():
        print_board(game)
        print(f"\n{game.current_turn.capitalize()}'s turn")
        
        move_input = input("Enter move (or 'quit'): ").lower()
        if move_input == 'quit':
            break
            
        move = get_move_input()
        if move is None:
            print("Invalid input format! Use 'e2 e4' format.")
            continue
            
        from_pos, to_pos = move
        if game.make_move(from_pos, to_pos):
            print("Move made successfully!")
        else:
            print("Invalid move! Try again.")
    
    print("\nGame Over!")
    if game.winner:
        print(f"{game.winner.capitalize()} wins!")
    else:
        print("It's a draw!")

if __name__ == "__main__":
    main()