from flask import Flask, jsonify, request, send_from_directory
from game.game_state import GameState
import os

app = Flask(__name__, static_folder="../js")
game = GameState()

def serialize_board(board):
    """Serialize the board to a simple list of dicts for the frontend."""
    result = []
    for row in range(8):
        row_data = []
        for col in range(8):
            piece = board.get_piece(row, col)
            if piece:
                row_data.append({
                    "type": piece.__class__.__name__,
                    "color": piece.color
                })
            else:
                row_data.append(None)
        result.append(row_data)
    return result

def serialize_captured(captured):
    # Return a list of piece dicts for each color
    return {
        'white': [{'type': p.__class__.__name__, 'color': p.color} for p in captured['white']],
        'black': [{'type': p.__class__.__name__, 'color': p.color} for p in captured['black']]
    }

@app.route("/api/board")
def get_board():
    return jsonify({
        "board": serialize_board(game.board),
        "turn": game.current_turn,
        "game_over": game.is_game_over(),
        "winner": game.winner,
        "captured": serialize_captured(game.captured),
        "in_check": getattr(game, 'in_check', False)
    })

@app.route("/api/move", methods=["POST"])
def make_move():
    data = request.get_json()
    from_pos = tuple(data.get("from"))
    to_pos = tuple(data.get("to"))
    promotion = data.get("promotion")
    success = game.make_move(from_pos, to_pos, promotion)
    return jsonify({
        "success": success,
        "board": serialize_board(game.board),
        "turn": game.current_turn,
        "captured": serialize_captured(game.captured),
        "in_check": getattr(game, 'in_check', False),
        "game_over": game.is_game_over(),
        "winner": game.winner
    })

@app.route("/api/reset", methods=["POST"])
def reset_game():
    global game
    game = GameState()
    return jsonify({
        "success": True,
        "board": serialize_board(game.board),
        "turn": game.current_turn,
        "captured": serialize_captured(game.captured)
    })

@app.route("/api/moves", methods=["POST"])
def get_moves():
    data = request.get_json()
    pos = tuple(data.get("position"))
    moves = game.get_valid_moves(pos)
    return jsonify({"moves": moves})

@app.route("/")
def serve_index():
    return send_from_directory(app.static_folder, "index.html")

@app.route("/<path:path>")
def serve_static(path):
    return send_from_directory(app.static_folder, path)

if __name__ == "__main__":
    app.run(debug=True)