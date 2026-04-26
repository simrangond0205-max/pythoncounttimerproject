import random
import time

# Snakes and Ladders configuration
SNAKES = {
    16: 6,
    47: 26,
    49: 11,
    56: 53,
    62: 19,
    64: 60,
    87: 24,
    93: 73,
    95: 75,
    98: 78
}

LADDERS = {
    1: 38,
    4: 14,
    9: 31,
    21: 42,
    28: 84,
    36: 44,
    51: 67,
    71: 91,
    80: 100
}

def roll_dice():
    return random.randint(1, 6)

def move_player(position, dice_value):
    print(f"Rolled a {dice_value}")
    position += dice_value
    if position > 100:
        print("Can't move. Need exact number to reach 100.")
        return position - dice_value  # undo move
    if position in SNAKES:
        print(f"Oops! Bitten by a snake 🐍. Down from {position} to {SNAKES[position]}")
        return SNAKES[position]
    elif position in LADDERS:
        print(f"Yay! Climbed a ladder 🪜. Up from {position} to {LADDERS[position]}")
        return LADDERS[position]
    else:
        return position

def play_game():
    pos1 = 0
    pos2 = 0
    turn = 0  # 0 = Player 1, 1 = Player 2

    print("🎲 Welcome to Snake and Ladder!")
    print("First player to reach 100 wins!\n")

    while True:
        current_player = "Player 1" if turn == 0 else "Player 2"
        input(f"{current_player}'s turn. Press Enter to roll the dice...")
        dice = roll_dice()
        if turn == 0:
            pos1 = move_player(pos1, dice)
            print(f"Player 1 is now on {pos1}\n")
            if pos1 == 100:
                print("🎉 Player 1 wins!")
                break
        else:
            pos2 = move_player(pos2, dice)
            print(f"Player 2 is now on {pos2}\n")
            if pos2 == 100:
                print("🎉 Player 2 wins!")
                break

        turn = 1 - turn  # switch turn
        time.sleep(1)

if __name__ == "__main__":
    play_game()
