# Program 6: Simulated Annealing for the Travelling Salesman Problem (8 cities)
import math, random, itertools
random.seed(7)

CITIES = {"A": (0, 0), "B": (2, 6), "C": (5, 2), "D": (6, 6),
          "E": (8, 3), "F": (3, 9), "G": (9, 8), "H": (1, 3)}
names = list(CITIES)

def dist(a, b):
    (x1, y1), (x2, y2) = CITIES[a], CITIES[b]
    return math.hypot(x1 - x2, y1 - y2)

def tour_length(tour):              # energy / cost function E(s)
    return sum(dist(tour[i], tour[(i + 1) % len(tour)]) for i in range(len(tour)))

def neighbour(tour):                # 2-opt move: reverse a random segment
    i, j = sorted(random.sample(range(len(tour)), 2))
    return tour[:i] + tour[i:j + 1][::-1] + tour[j + 1:]

def simulated_annealing(T=100.0, T_min=0.001, alpha=0.95, moves_per_T=100):
    current = names[:]
    random.shuffle(current)
    cur_cost = tour_length(current)
    best, best_cost = current[:], cur_cost
    print(f"Initial tour : {' '.join(current)}   cost = {cur_cost:.2f}\n")
    level = 0
    while T > T_min:
        for _ in range(moves_per_T):
            cand = neighbour(current)
            cand_cost = tour_length(cand)
            delta = cand_cost - cur_cost            # change in energy
            if delta < 0 or random.random() < math.exp(-delta / T):
                current, cur_cost = cand, cand_cost  # accept (always if better)
                if cur_cost < best_cost:
                    best, best_cost = current[:], cur_cost
        if level % 40 == 0:
            print(f"T = {T:8.3f}  current = {cur_cost:6.2f}  best = {best_cost:6.2f}")
        T *= alpha                                  # cooling schedule
        level += 1
    return best, best_cost

if __name__ == "__main__":
    best, cost = simulated_annealing()
    print(f"\nSA best tour : {' '.join(best)} {best[0]}   cost = {cost:.2f}")
    opt = min(tour_length([names[0]] + list(p)) for p in itertools.permutations(names[1:]))
    print(f"Optimal (brute force check) cost = {opt:.2f}")
