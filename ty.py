from flask import Flask, jsonify, render_template_string
import random
import threading
import webbrowser

app = Flask(__name__)

# Player positions
positions = {"player1": 1, "player2": 1}
turn = "player1"

# Define positions for snakes and ladders
snakes = {16: 6, 47: 26, 49: 11, 62: 19, 64: 60, 87: 24, 93: 73, 95: 75, 98: 78}
ladders = {1: 38, 4: 14, 9: 31, 21: 42, 28: 84, 51: 67, 71: 91, 80: 100}

@app.route("/")
def game():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Snake & Ladder Game</title>
        <style>
            body { font-family: Arial; text-align: center; background: #f0f0f0; }
            table { border-collapse: collapse; margin: 20px auto; }
            td {
                width: 40px; height: 40px;
                border: 1px solid #aaa;
                text-align: center; vertical-align: middle;
                position: relative;
                background-color: #fff;
            }
            .player1 { background-color: limegreen; border-radius: 50%; width: 15px; height: 15px; position: absolute; top: 5px; left: 5px; }
            .player2 { background-color: red; border-radius: 50%; width: 15px; height: 15px; position: absolute; bottom: 5px; right: 5px; }
            .snake { color: red; font-size: 20px; position: absolute; top: 8px; left: 8px; }
            .ladder { color: green; font-size: 20px; position: absolute; bottom: 8px; right: 8px; }
            #status { font-size: 18px; margin-top: 20px; }
            button { padding: 10px 20px; font-size: 18px; }
        </style>
        <script>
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
            let counter = 100;
            for (let i = 0; i < 10; i++) {
                const row = document.createElement("tr");
                for (let j = 0; j < 10; j++) {
                    const cell = document.createElement("td");
                    let pos = (i % 2 === 0) ? counter - j : counter - (9 - j);
                    cell.innerHTML = pos;

                    // Mark player positions
                    if (positions.player1 == pos) {
                        let p1 = document.createElement("div");
                        p1.className = "player1";
                        cell.appendChild(p1);
                    }
                    if (positions.player2 == pos) {
                        let p2 = document.createElement("div");
                        p2.className = "player2";
                        cell.appendChild(p2);
                    }

                    // Mark Snakes
                    if (snakes[pos]) {
                        let snake = document.createElement("div");
                        snake.className = "snake";
                        snake.innerHTML = "🐍";
                        cell.appendChild(snake);
                    }

                    // Mark Ladders
                    if (ladders[pos]) {
                        let ladder = document.createElement("div");
                        ladder.className = "ladder";
                        ladder.innerHTML = "🪜";
                        cell.appendChild(ladder);
                    }

                    row.appendChild(cell);
                }
                board.appendChild(row);
                counter -= 10;
            }
        }

        window.onload = () => {
            renderBoard({player1: 1, player2: 1});
        };
        </script>
    </head>
    <body>
        <h1>🐍 Snake & 🪜 Ladder Game</h1>
        <button onclick="rollDice()">🎲 Roll Dice</button>
        <div id="status">Game started. Player 1's turn.</div>
        <table id="board"></table>
    </body>
    </html>
    '''

@app.route("/roll", methods=["POST"])
def roll():
    global turn, positions

    dice = random.randint(1, 6)
    msg = f"{turn} rolled a {dice}"
    pos = positions[turn] + dice

    if pos > 100:
        msg += " — can't move!"
        pos = positions[turn]
    else:
        if pos in snakes:
            msg += f", bitten by 🐍! Down to {snakes[pos]}"
            pos = snakes[pos]
        elif pos in ladders:
            msg += f", climbed 🪜! Up to {ladders[pos]}"
            pos = ladders[pos]

    positions[turn] = pos

    if pos == 100:
        msg = f"🎉 {turn.upper()} WINS! 🎉"
        # Start a new game after 3 seconds
        threading.Timer(3, reset_game).start()
        return jsonify(message=msg, positions=positions, gameOver=True)

    # switch turn
    turn = "player2" if turn == "player1" else "player1"
    return jsonify(message=msg, positions=positions, gameOver=False)

def reset_game():
    global positions, turn
    positions = {"player1": 1, "player2": 1}
    turn = "player1"
    threading.Timer(1, open_browser).start()

def open_browser():
    webbrowser.open("http://127.0.0.1:5000")

if __name__ == "__main__":
    threading.Timer(1, open_browser).start()
    app.run()
