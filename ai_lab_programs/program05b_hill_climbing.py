# Program 5(b): Hill Climbing (steepest-ascent, random restart) for the 8-Queens problem
import random
N = 8
random.seed(3)

def conflicts(state):
    """h(n): number of queen pairs attacking each other. state[col] = row of the queen."""
    h = 0
    for i in range(N):
        for j in range(i + 1, N):
            if state[i] == state[j] or abs(state[i] - state[j]) == j - i:
                h += 1
    return h

def best_neighbour(state):
    best, best_h = state, conflicts(state)
    for col in range(N):                # move one queen inside its column
        for row in range(N):
            if row != state[col]:
                nb = state[:]
                nb[col] = row
                h = conflicts(nb)
                if h < best_h:
                    best, best_h = nb, h
    return best, best_h

def hill_climb(state):
    current, cur_h, steps = state, conflicts(state), 0
    while True:
        nb, nb_h = best_neighbour(current)
        if nb_h >= cur_h:               # no better neighbour: peak / local optimum
            return current, cur_h, steps
        current, cur_h, steps = nb, nb_h, steps + 1

def random_restart_hill_climbing():
    restarts = 0
    while True:
        start = [random.randrange(N) for _ in range(N)]
        sol, h, steps = hill_climb(start)
        print(f"Run {restarts + 1}: start h = {conflicts(start):2d}, "
              f"stopped at h = {h}, after {steps} climbing steps")
        if h == 0:
            return sol
        restarts += 1

def show(state):
    for row in range(N):
        print(" " + " ".join("Q" if state[col] == row else "." for col in range(N)))

if __name__ == "__main__":
    solution = random_restart_hill_climbing()
    print("\nSolution (queen row for each column):", solution)
    show(solution)
