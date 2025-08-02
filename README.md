# Chess Game

A modern, modular Python chess game with a responsive UI, comprehensive gameplay features, and pluggable AI opponents.

## Project Overview
- Complete chess game with all standard rules
- Modern, responsive user interface (Tkinter primary, PyQt optional)
- Game state management and move validation
- Game history, replay, and save/load functionality
- Multiple game modes: human vs human, human vs AI
- Pluggable AI with different difficulty levels

## Features
- Legal move highlighting and validation
- Game history and replay
- Configurable AI opponent
- Save/load games
- Analysis tools (planned)
- Sound effects (planned)

## Technology Stack
- **Language:** Python 3.8+
- **UI:** Tkinter (default), PyQt (optional)
- **Testing:** pytest
- **Formatting:** Black
- **Linting:** flake8
- **Type Checking:** mypy

## Installation
1. Clone the repository:
   ```bash
   git clone <repo-url>
   cd Chess
   ```
2. (Recommended) Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage
- Run the main application:
  ```bash
  python src/main.py
  ```
- Run tests:
  ```bash
  pytest
  ```

## Project Structure
```
Chess/
├── src/
│   ├── game/
│   ├── main.py
│   └── webapp.py
├── assets/
├── tests/
├── requirements.txt
├── memory-bank/
└── README.md
```

## Contributing
- Follow PEP 8 and use Black for formatting
- Add type hints and docstrings to all functions
- Write or update tests for new features
- Submit pull requests with clear descriptions

## Roadmap
- [ ] Special moves: castling, en passant, pawn promotion
- [ ] Check and checkmate detection
- [ ] Advanced AI and analysis tools
- [ ] Enhanced UI and accessibility
- [ ] Multiplayer support (future)

## License
MIT License