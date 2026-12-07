# Program 2: Solve the 8-Puzzle using Breadth-First Search (BFS)
from collections import deque

START = (8, 1, 3,
         4, 0, 2,
         7, 6, 5)      # 0 represents the blank tile
GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)
MOVES = {"Up": -3, "Down": 3, "Left": -1, "Right": 1}   # movement of the BLANK

def show(state):
    for r in range(0, 9, 3):
        print(" " + " ".join(str(t) if t else "_" for t in state[r:r + 3]))

def is_solvable(state):
    tiles = [t for t in state if t != 0]
    inversions = sum(1 for i in range(8) for j in range(i + 1, 8) if tiles[i] > tiles[j])
    return inversions % 2 == 0      # rule for a 3x3 board

def neighbours(state):
    z = state.index(0)
    row, col = divmod(z, 3)
    for move, d in MOVES.items():
        if (move == "Up" and row == 0) or (move == "Down" and row == 2) \
           or (move == "Left" and col == 0) or (move == "Right" and col == 2):
            continue                # move falls off the board
        s = list(state)
        s[z], s[z + d] = s[z + d], s[z]     # slide the blank
        yield move, tuple(s)

def bfs(start, goal):
    frontier = deque([start])       # FIFO queue
    parent = {start: None}          # also acts as the 'visited' set
    while frontier:
        state = frontier.popleft()
        if state == goal:           # goal test
            path = []
            while parent[state] is not None:
                prev, move = parent[state]
                path.append((move, state))
                state = prev
            return path[::-1], len(parent)
        for move, nxt in neighbours(state):
            if nxt not in parent:
                parent[nxt] = (state, move)
                frontier.append(nxt)
    return None, len(parent)

if __name__ == "__main__":
    print("Initial state:")
    show(START)
    if not is_solvable(START):
        print("This puzzle is NOT solvable.")
    else:
        path, generated = bfs(START, GOAL)
        print(f"\nSolved in {len(path)} moves ({generated} states generated)\n")
        for step, (move, state) in enumerate(path, 1):
            print(f"Step {step}: move blank {move}")
            show(state)
