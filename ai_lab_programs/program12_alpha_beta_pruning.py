# Program 12: Minimax with Alpha-Beta Pruning on a game tree
import math

# Tree as nested lists: depth 0 = MAX, depth 1 = MIN, depth 2 = MAX, then leaves
TREE = [[[3, 5], [6, 9]],
        [[1, 2], [0, -1]]]
leaves_seen = 0

def alphabeta(node, depth, alpha, beta, maximizing):
    global leaves_seen
    if not isinstance(node, list):          # leaf: return its utility value
        leaves_seen += 1
        return node
    indent = "  " * depth
    if maximizing:
        best = -math.inf
        for i, child in enumerate(node):
            val = alphabeta(child, depth + 1, alpha, beta, False)
            best = max(best, val)
            alpha = max(alpha, best)
            if alpha >= beta:               # beta cut-off
                print(f"{indent}PRUNED {len(node) - i - 1} branch(es) below MAX node "
                      f"(alpha={alpha} >= beta={beta})")
                break
        print(f"{indent}MAX node at depth {depth} returns {best}")
        return best
    best = math.inf
    for i, child in enumerate(node):
        val = alphabeta(child, depth + 1, alpha, beta, True)
        best = min(best, val)
        beta = min(beta, best)
        if alpha >= beta:                   # alpha cut-off
            print(f"{indent}PRUNED {len(node) - i - 1} branch(es) below MIN node "
                  f"(alpha={alpha} >= beta={beta})")
            break
    print(f"{indent}MIN node at depth {depth} returns {best}")
    return best

if __name__ == "__main__":
    total_leaves = 8
    value = alphabeta(TREE, 0, -math.inf, math.inf, True)
    print(f"\nOptimal value at the root = {value}")
    print(f"Leaf nodes evaluated: {leaves_seen} of {total_leaves}")
