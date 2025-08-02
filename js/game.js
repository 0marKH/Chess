const pieceUnicode = {
    'Pawn':   { 'white': '♙', 'black': '♟' },
    'Rook':   { 'white': '♖', 'black': '♜' },
    'Knight': { 'white': '♘', 'black': '♞' },
    'Bishop': { 'white': '♗', 'black': '♝' },
    'Queen':  { 'white': '♕', 'black': '♛' },
    'King':   { 'white': '♔', 'black': '♚' }
};

let selected = null;
let boardState = null;
let turn = 'white';
let possibleMoves = [];
let captured = { white: [], black: [] };
let promotionCallback = null;

function fetchBoard() {
    fetch('/api/board')
        .then(res => res.json())
        .then(data => {
            boardState = data.board;
            turn = data.turn;
            captured = data.captured;
            selected = null;
            possibleMoves = [];
            renderBoard();
            renderCaptured();
            updateStatus(data);
        });
}

function fetchPossibleMoves(row, col) {
    fetch('/api/moves', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ position: [row, col] })
    })
    .then(res => res.json())
    .then(data => {
        possibleMoves = data.moves;
        renderBoard();
    });
}

function renderBoard() {
    const board = document.getElementById('board');
    board.innerHTML = '';
    for (let row = 0; row < 8; row++) {
        for (let col = 0; col < 8; col++) {
            const square = document.createElement('div');
            square.className = 'square ' + ((row + col) % 2 === 0 ? 'light' : 'dark');
            square.dataset.row = row;
            square.dataset.col = col;
            if (selected && selected[0] === row && selected[1] === col) {
                square.classList.add('selected');
            }
            if (possibleMoves.some(([r, c]) => r === row && c === col)) {
                square.classList.add('possible-move');
            }
            const piece = boardState[row][col];
            if (piece) {
                square.textContent = pieceUnicode[piece.type][piece.color];
            }
            square.onclick = () => handleSquareClick(row, col);
            board.appendChild(square);
        }
    }
}

function renderCaptured() {
    const whiteDiv = document.getElementById('captured-white');
    const blackDiv = document.getElementById('captured-black');
    whiteDiv.innerHTML = '';
    blackDiv.innerHTML = '';
    captured.white.forEach(piece => {
        whiteDiv.appendChild(renderPieceIcon(piece.type, piece.color, 28));
    });
    captured.black.forEach(piece => {
        blackDiv.appendChild(renderPieceIcon(piece.type, piece.color, 28));
    });
}

function renderPieceIcon(type, color, size=32) {
    // For now, fallback to Unicode, but this is where SVG can be used
    const span = document.createElement('span');
    span.style.fontSize = size + 'px';
    span.textContent = pieceUnicode[type][color];
    return span;
}

function showPromotionModal(color, callback) {
    // Remove existing modal if any
    let modal = document.getElementById('promotion-modal');
    if (modal) modal.remove();
    modal = document.createElement('div');
    modal.id = 'promotion-modal';
    modal.style.position = 'fixed';
    modal.style.left = '0';
    modal.style.top = '0';
    modal.style.width = '100vw';
    modal.style.height = '100vh';
    modal.style.background = 'rgba(0,0,0,0.4)';
    modal.style.display = 'flex';
    modal.style.alignItems = 'center';
    modal.style.justifyContent = 'center';
    modal.style.zIndex = '1000';
    const box = document.createElement('div');
    box.style.background = '#fff';
    box.style.padding = '32px 24px';
    box.style.borderRadius = '12px';
    box.style.boxShadow = '0 4px 24px rgba(0,0,0,0.18)';
    box.style.display = 'flex';
    box.style.gap = '18px';
    box.style.justifyContent = 'center';
    box.style.alignItems = 'center';
    box.innerHTML = '<b>Promote pawn to:</b>';
    ['Queen','Rook','Bishop','Knight'].forEach(type => {
        const btn = document.createElement('button');
        btn.style.fontSize = '32px';
        btn.style.margin = '0 6px';
        btn.style.padding = '8px 12px';
        btn.style.borderRadius = '8px';
        btn.style.border = '1px solid #bbb';
        btn.style.background = '#f0f0f0';
        btn.style.cursor = 'pointer';
        btn.innerHTML = pieceUnicode[type][color];
        btn.onclick = () => {
            modal.remove();
            callback(type);
        };
        box.appendChild(btn);
    });
    modal.appendChild(box);
    document.body.appendChild(modal);
}

function handleSquareClick(row, col) {
    const clickSound = document.getElementById('click-sound');
    if (clickSound) clickSound.play();
    if (!selected) {
        // Select a piece
        const piece = boardState[row][col];
        if (piece && piece.color === turn) {
            selected = [row, col];
            fetchPossibleMoves(row, col);
        }
    } else {
        // Unselect if clicking the same piece
        if (selected[0] === row && selected[1] === col) {
            selected = null;
            possibleMoves = [];
            renderBoard();
            return;
        }
        // Try to move
        const piece = boardState[selected[0]][selected[1]];
        const isPawn = piece && piece.type === 'Pawn';
        const promotionRow = (piece && piece.color === 'white') ? 0 : 7;
        if (isPawn && row === promotionRow) {
            showPromotionModal(piece.color, (promotionType) => {
                sendMove(selected, [row, col], promotionType);
            });
        } else if (possibleMoves.some(([r, c]) => r === row && c === col)) {
            sendMove(selected, [row, col]);
        } else {
            // If clicking another of your pieces, switch selection
            const piece2 = boardState[row][col];
            if (piece2 && piece2.color === turn) {
                selected = [row, col];
                fetchPossibleMoves(row, col);
            } else {
                // Clicked an invalid square, just unselect
                selected = null;
                possibleMoves = [];
                renderBoard();
            }
        }
    }
}

function sendMove(from, to, promotion) {
    fetch('/api/move', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ from, to, promotion })
    })
    .then(res => res.json())
    .then(data => {
        if (data.success) {
            selected = null;
            possibleMoves = [];
            boardState = data.board;
            turn = data.turn;
            captured = data.captured;
            renderBoard();
            renderCaptured();
            updateStatus(data);
            const moveSound = document.getElementById('move-sound');
            if (moveSound) moveSound.play();
        } else {
            alert('Invalid move!');
        }
    });
}

function updateStatus(data) {
    const status = document.getElementById('status');
    if (data.game_over) {
        if (data.winner) {
            status.textContent = `${data.winner.charAt(0).toUpperCase() + data.winner.slice(1)} wins!`;
        } else {
            status.textContent = "It's a draw!";
        }
    } else if (data.in_check) {
        status.textContent = `${turn.charAt(0).toUpperCase() + turn.slice(1)} is in check! Move your king!`;
    } else {
        status.textContent = `${turn.charAt(0).toUpperCase() + turn.slice(1)}'s turn`;
    }
}

document.getElementById('reset').onclick = function() {
    fetch('/api/reset', { method: 'POST' })
        .then(res => res.json())
        .then(() => {
            selected = null;
            possibleMoves = [];
            fetchBoard();
        });
};

window.onload = fetchBoard;
