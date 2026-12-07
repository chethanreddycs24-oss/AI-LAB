# Program 11: FOL Knowledge Base + Forward Chaining ("West is a criminal" problem)
# Variables are lowercase (x, y, z); constants and predicates start with a capital letter.

def parse(s):
    term, _ = _parse(s.replace(" ", ""))
    return term

def _parse(s):
    i = 0
    while i < len(s) and s[i] not in "(),":
        i += 1
    name = s[:i]
    if i < len(s) and s[i] == "(":
        args, rest = [], s[i + 1:]
        while True:
            arg, rest = _parse(rest)
            args.append(arg)
            if rest[0] == ",":
                rest = rest[1:]
            else:
                rest = rest[1:]
                break
        return (name, *args), rest
    return name, s[i:]

def is_var(t): return isinstance(t, str) and t[0].islower()
def tstr(t): return t if isinstance(t, str) else t[0] + "(" + ",".join(tstr(a) for a in t[1:]) + ")"

def subst(t, theta):
    if isinstance(t, str):
        return subst(theta[t], theta) if t in theta else t
    return (t[0],) + tuple(subst(a, theta) for a in t[1:])

def unify(x, y, theta):
    if theta is None: return None
    if x == y: return theta
    if is_var(x): return unify_var(x, y, theta)
    if is_var(y): return unify_var(y, x, theta)
    if isinstance(x, tuple) and isinstance(y, tuple) and x[0] == y[0] and len(x) == len(y):
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is None: return None
        return theta
    return None

def unify_var(v, x, theta):
    if v in theta: return unify(theta[v], x, theta)
    if isinstance(x, str) and x in theta: return unify(v, theta[x], theta)
    new = dict(theta); new[v] = x
    return new

# ---------------- Knowledge base (Definite / Horn clauses) -----------------------------------
RULES = [
    "American(x) & Weapon(y) & Sells(x,y,z) & Hostile(z) => Criminal(x)",   # Rule 1
    "Missile(x) & Owns(Nono,x) => Sells(West,x,Nono)",                      # Rule 2
    "Missile(x) => Weapon(x)",                                              # Rule 3
    "Enemy(x,America) => Hostile(x)",                                       # Rule 4
]
FACTS = ["American(West)", "Enemy(Nono,America)", "Owns(Nono,M1)", "Missile(M1)"]
QUERY = "Criminal(West)"

rules = [([parse(p) for p in r.split("=>")[0].split("&")], parse(r.split("=>")[1])) for r in RULES]
facts = [parse(f) for f in FACTS]

def match(premises, facts, theta):
    """Generate every substitution that makes ALL premises match known facts."""
    if not premises:
        yield theta
        return
    for fact in facts:
        t = unify(premises[0], fact, dict(theta))
        if t is not None:
            yield from match(premises[1:], facts, t)

def forward_chain(query):
    iteration = 0
    while True:
        iteration += 1
        new = []
        print(f"\nIteration {iteration}:")
        for no, (premises, concl) in enumerate(rules, 1):
            for theta in match(premises, facts, {}):
                c = subst(concl, theta)
                if c not in facts and c not in new:
                    binding = ", ".join(f"{v}={tstr(subst(v, theta))}" for v in sorted(theta))
                    print(f"  Rule {no} fires with [{binding}] => new fact {tstr(c)}")
                    new.append(c)
        if not new:
            print("  (no new facts - fixed point reached)")
            return False
        facts.extend(new)
        if query in facts:
            return True

if __name__ == "__main__":
    print("Initial facts:", ", ".join(tstr(f) for f in facts))
    ok = forward_chain(parse(QUERY))
    print(f"\nQuery {QUERY} is", "PROVED (derived from the KB)" if ok else "NOT provable")
