<!DOCTYPE html>
<html>
<head>
    <title>Snake & Ladder</title>
    <style>
        body {
            font-family: Arial;
            background: url('board.jpg') no-repeat center center;
            background-size: cover;
            text-align: center;
        }
        table {
            border-collapse: collapse;
            margin: auto;
            position: relative;
            background: rgba(255,255,255,0.8);
        }
        td {
            width: 60px;
            height: 60px;
            border: 1px solid #333;
            text-align: center;
            vertical-align: middle;
            position: relative;
        }
        .player1, .player2 {
            width: 20px;
            height: 20px;
            border-radius: 50%;
            position: absolute;
        }
        .player1 { background: limegreen; top: 5px; left: 5px; }
        .player2 { background: red; bottom: 5px; right: 5px; }
        .snake-img, .ladder-img {
            position: absolute;
            width: 50px;
            height: 100px;
            z-index: 1;
            pointer-events: none;
        }
    </style>
</head>
<body>
    <h1>🎲 Snake & Ladder 🎲</h1>
    <button onclick="rollDice()">Roll Dice</button>
    <p id="status">Game started! Player 1's turn</p>
    <div id="board-container" style="position: relative;">
        <table id="board"></table>
    </div>

<script>
const snakeVisuals = {98: 78, 95: 75, 93: 73, 87: 24, 64: 60, 62: 19, 49: 11, 47: 26, 16: 6};
const ladderVisuals = {1: 38, 4: 14, 9: 31, 21: 42, 28: 84, 51: 67, 71: 91, 80: 100};

function rollDice() {
    fetch("/roll", { method: "POST" })
        .then(res => res.json())
        .then(data => {
            document.getElementById("status").innerText = data.message;
            renderBoard(data.positions);
        });
}

function renderBoard(positions) {
    const board = document.getElementById("board");
    board.innerHTML = "";
    const container = document.getElementById("board-container");
    document.querySelectorAll(".snake-img, .ladder-img").forEach(e => e.remove());

    let counter = 100;
    for (let i = 0; i < 10; i++) {
        const row = document.createElement("tr");
        for (let j = 0; j < 10; j++) {
            const cell = document.createElement("td");
            const pos = (i % 2 === 0) ? counter - j : counter - (9 - j);
            cell.innerText = pos;

            if (positions.player1 === pos) {
                const p1 = document.createElement("div");
                p1.className = "player1";
                cell.appendChild(p1);
            }
            if (positions.player2 === pos) {
                const p2 = document.createElement("div");
                p2.className = "player2";
                cell.appendChild(p2);
            }

            row.appendChild(cell);
        }
        board.appendChild(row);
        counter -= 10;
    }

    // Place snakes and ladders
    for (const [start, end] of Object.entries(snakeVisuals)) {
        const img = document.createElement("img");
        img.src = "snake.png";
        img.className = "snake-img";
        container.appendChild(img);
        positionImage(img, start, end);
    }
    for (const [start, end] of Object.entries(ladderVisuals)) {
        const img = document.createElement("img");
        img.src = "ladder.png";
        img.className = "ladder-img";
        container.appendChild(img);
        positionImage(img, start, end);
    }
}

function positionImage(img, start, end) {
    const cell1 = getCell(start);
    const cell2 = getCell(end);
    if (cell1 && cell2) {
        const rect1 = cell1.getBoundingClientRect();
        const rect2 = cell2.getBoundingClientRect();
        const top = Math.min(rect1.top, rect2.top);
        const left = Math.min(rect1.left, rect2.left);
        img.style.top = (top - board.offsetTop + window.scrollY) + "px";
        img.style.left = (left - board.offsetLeft + window.scrollX) + "px";
    }
}

function getCell(pos) {
    const tds = document.querySelectorAll("td");
    for (let td of tds) {
        if (td.innerText == pos) return td;
    }
    return null;
}

window.onload = () => renderBoard({player1: 1, player2: 1});
</script>
</body>
</html>
