"""
print("Hello World")
"""

import random

# Grid size
ROWS, COLS = 4, 4

# Initialize grid with safe cells
grid = [['Safe' for _ in range(COLS)] for _ in range(ROWS)]

# Place hazards
for _ in range(3):  # pits
    r, c = random.randint(0, ROWS-1), random.randint(0, COLS-1)
    grid[r][c] = 'PIT'
for _ in range(1):  # Wumpus
    r, c = random.randint(0, ROWS-1), random.randint(0, COLS-1)
    grid[r][c] = 'WUMPUS'
for _ in range(1):  # Gold
    r, c = random.randint(0, ROWS-1), random.randint(0, COLS-1)
    grid[r][c] = 'GOLD'
for _ in range(1):  # Player
    r, c = 0, 0
    grid[r][c] = 'PLAYER'

# Agent start position
row, col = 0, 0

print("Wumpus World (4x4) — Use w/s/a/d to move")
print("Grid:")
for r in range(ROWS):
    print(" ".join(grid[r]))

while True:
    move = input("Move (w/s/a/d) or 'q' to quit: ").strip().lower()
    if move == 'q':
        break
    if move == 'w' and row > 0:
        row -= 1
    elif move == 's' and row < ROWS-1:
        row += 1
    elif move == 'a' and col > 0:
        col -= 1
    elif move == 'd' and col < COLS-1:
        col += 1
    else:
        print("Invalid move")
        continue

    cell = grid[row][col]
    print(f"You are now at ({row},{col}) — {cell}")

    if cell == 'PIT':
        print("You fell into a pit! Game over.")
        break
    elif cell == 'WUMPUS':
        print("You encountered the Wumpus! Game over.")
        break
    elif cell == 'GOLD':
        print("You found the gold!")
        # Optional: end game or continue
        break

print("Game ended.")