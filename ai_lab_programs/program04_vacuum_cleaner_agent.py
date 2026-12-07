# Program 4: Simple Reflex Vacuum Cleaner Agent (two rooms: A and B)
def reflex_vacuum_agent(percept):
    """percept = (location, status) -> action"""
    location, status = percept
    if status == "Dirty":
        return "Suck"
    return "Right" if location == "A" else "Left"

def run(env, location, steps=6, verbose=True):
    score = 0
    if verbose:
        print(f"{'Step':<6}{'Percept':<18}{'Action':<8}State after the action")
    for t in range(1, steps + 1):
        percept = (location, env[location])
        action = reflex_vacuum_agent(percept)
        if action == "Suck":
            env[location] = "Clean"
            score += 10             # reward for cleaning a room
        elif action == "Right":
            location = "B"
            score -= 1              # cost of moving
        elif action == "Left":
            location = "A"
            score -= 1
        if verbose:
            print(f"{t:<6}{str(percept):<18}{action:<8}"
                  f"A={env['A']}, B={env['B']}, agent in {location}")
    return score

if __name__ == "__main__":
    print("Start: agent in A, both rooms Dirty\n")
    final = run({"A": "Dirty", "B": "Dirty"}, "A")
    print("Performance score =", final)
    print("\nAll 8 possible starting configurations:")
    for loc in ("A", "B"):
        for a in ("Clean", "Dirty"):
            for b in ("Clean", "Dirty"):
                s = run({"A": a, "B": b}, loc, verbose=False)
                print(f"  agent={loc} A={a:<5} B={b:<5} -> score {s}")
