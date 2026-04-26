from flask import Flask, request, jsonify
import random
import webbrowser
import threading

app = Flask(__name__)

# Game data
positions = {"player1": 0, "player2": 0}
turn = "player1"

snakes = {16: 6, 47: 26, 49: 11, 56: 53, 62: 19, 64: 60, 87: 24, 93: 73, 95: 75, 98: 78}
ladders = {1: 38, 4: 14, 9: 31, 21: 42, 28: 84, 36: 44, 51: 67, 71: 91, 80: 100}

@app.route("/")
def game():
    return '''
    <!DOCTYPE html>
    <html>
    <head>
        <title>Snake and Ladder Game</title>
        <script>
        function rollDice() {
            fetch("/roll", { method: "POST" })
            .then(res => res.json())
            .then(data => {
                document.getElementById("status").innerText = data.message;
                document.getElementById("pos1").innerText = data.positions.player1;
                document.getElementById("pos2").innerText = data.positions.player2;
            });
        }
        </script>
        <style>
            body { font-family: Arial; text-align: center; background: #f4f4f4; padding: 40px; }
            h1 { font-size: 28px; }
            button { padding: 10px 20px; font-size: 18px; margin: 20px; }
            .status { font-size: 18px; margin-top: 20px; }
        </style>
    </head>
    <body>
        <h1>🎲 Snake and Ladder (Web Game)</h1>
        <button onclick="rollDice()">Roll Dice</button>
        <div class="status" id="status">Click to start rolling!</div>
        <div>
            <p>Player 1 Position: <span id="pos1">0</span></p>
            <p>Player 2 Position: <span id="pos2">0</span></p>
        </div>
    </body>
    </html>
    '''

@app.route("/roll", methods=["POST"])
def roll():
    global turn, positions

    dice = random.randint(1, 6)
    current_pos = positions[turn] + dice
    msg = f"{turn} rolled a {dice}"

    if current_pos > 100:
        msg += " — can't move, need exact roll to win!"
        current_pos = positions[turn]
    else:
        if current_pos in snakes:
            msg += f", bitten by snake 🐍! Goes down to {snakes[current_pos]}"
            current_pos = snakes[current_pos]
        elif current_pos in ladders:
            msg += f", climbed ladder 🪜! Goes up to {ladders[current_pos]}"
            current_pos = ladders[current_pos]

    positions[turn] = current_pos

    if current_pos == 100:
        msg += f" 🎉 {turn.upper()} WINS! Game reset."
        positions = {"player1": 0, "player2": 0}
        turn = "player1"
        return jsonify(message=msg, positions=positions)

    turn = "player2" if turn == "player1" else "player1"
    return jsonify(message=msg, positions=positions)

# Automatically open browser when starting the Flask app
def open_browser():
    webbrowser.open("http://127.0.0.1:5000/")

if __name__ == "__main__":
    # Run the Flask app in a separate thread
    threading.Timer(1, open_browser).start()
    app.run(debug=True)
