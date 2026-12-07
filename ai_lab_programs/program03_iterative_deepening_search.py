# Program 3: Iterative Deepening Search (IDS / IDDFS)
graph = {
    "A": ["B", "C", "D"],
    "B": ["E", "F"],
    "C": ["G"],
    "D": ["H", "I"],
    "E": [], "F": ["J"], "G": [],
    "H": ["K"], "I": [], "J": [], "K": [],
}

def depth_limited_search(node, goal, limit, path, visited):
    """Returns 'found', 'cutoff' (limit reached) or 'failure' (nothing deeper exists)."""
    visited.append(node)
    path.append(node)
    if node == goal:
        return "found"
    if limit == 0:
        path.pop()
        return "cutoff"
    cutoff_occurred = False
    for child in graph[node]:
        if child in path:           # avoid cycles along the current path
            continue
        result = depth_limited_search(child, goal, limit - 1, path, visited)
        if result == "found":
            return "found"
        if result == "cutoff":
            cutoff_occurred = True
    path.pop()
    return "cutoff" if cutoff_occurred else "failure"

def iterative_deepening_search(start, goal, max_depth=10):
    for limit in range(max_depth + 1):      # 0, 1, 2, 3, ...
        path, visited = [], []
        result = depth_limited_search(start, goal, limit, path, visited)
        print(f"Depth limit {limit}: visited = {visited}")
        if result == "found":
            return path, limit
        if result == "failure":             # whole graph explored, goal absent
            break
    return None, None

if __name__ == "__main__":
    start, goal = "A", "K"
    path, depth = iterative_deepening_search(start, goal)
    if path:
        print(f"\nGoal {goal} found at depth {depth}")
        print("Path:", " -> ".join(path))
    else:
        print("Goal not reachable")
