# Program 5(a): A* Search on the 8-Puzzle (heuristic = Manhattan distance)
import heapq

START = (1, 2, 3,
         5, 6, 0,
         7, 8, 4)
GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

def show(state):
    for r in range(0, 9, 3):
        print(" " + " ".join(str(t) if t else "_" for t in state[r:r + 3]))

def manhattan(state):               # h(n)
    total = 0
    for pos, tile in enumerate(state):
        if tile != 0:
            goal_pos = GOAL.index(tile)
            total += abs(pos // 3 - goal_pos // 3) + abs(pos % 3 - goal_pos % 3)
    return total

def neighbours(state):
    z = state.index(0)
    row, col = divmod(z, 3)
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        r, c = row + dr, col + dc
        if 0 <= r < 3 and 0 <= c < 3:
            s = list(state)
            s[z], s[r * 3 + c] = s[r * 3 + c], s[z]
            yield tuple(s)

def a_star(start, goal):
    open_list = [(manhattan(start), 0, start)]      # entries are (f, g, state)
    g_cost = {start: 0}
    parent = {start: None}
    closed = set()
    while open_list:
        f, g, state = heapq.heappop(open_list)      # node with the smallest f = g + h
        if state in closed:
            continue
        if state == goal:
            path = []
            while state is not None:
                path.append(state)
                state = parent[state]
            return path[::-1], len(closed)
        closed.add(state)
        for nxt in neighbours(state):
            new_g = g + 1                           # every move costs 1
            if nxt not in g_cost or new_g < g_cost[nxt]:
                g_cost[nxt] = new_g
                parent[nxt] = state
                heapq.heappush(open_list, (new_g + manhattan(nxt), new_g, nxt))
    return None, len(closed)

if __name__ == "__main__":
    path, expanded = a_star(START, GOAL)
    print(f"Solution length = {len(path) - 1} moves, nodes expanded = {expanded}\n")
    for g, state in enumerate(path):
        h = manhattan(state)
        print(f"Step {g}: g = {g}, h = {h}, f = {g + h}")
        show(state)
