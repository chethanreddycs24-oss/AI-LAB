# Program 9: Unification in First-Order Logic
# Convention: variables start with a lowercase letter (x, y);
# constants / functions / predicates start with an Uppercase letter.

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
            else:                       # closing bracket
                rest = rest[1:]
                break
        return (name, *args), rest
    return name, s[i:]

def is_var(t):
    return isinstance(t, str) and t[0].islower()

def tstr(t):
    return t if isinstance(t, str) else t[0] + "(" + ",".join(tstr(a) for a in t[1:]) + ")"

def subst(t, theta):                    # apply substitution completely
    if isinstance(t, str):
        return subst(theta[t], theta) if t in theta else t
    return (t[0],) + tuple(subst(a, theta) for a in t[1:])

def occurs(v, t, theta):                # occurs check
    if v == t:
        return True
    if isinstance(t, str):
        return t in theta and occurs(v, theta[t], theta)
    return any(occurs(v, a, theta) for a in t[1:])

def unify(x, y, theta):
    if theta is None:
        return None                     # failure already
    if x == y:
        return theta
    if is_var(x):
        return unify_var(x, y, theta)
    if is_var(y):
        return unify_var(y, x, theta)
    if isinstance(x, tuple) and isinstance(y, tuple):
        if x[0] != y[0] or len(x) != len(y):    # different predicate / arity
            return None
        for a, b in zip(x[1:], y[1:]):
            theta = unify(a, b, theta)
            if theta is None:
                return None
        return theta
    return None                         # two different constants

def unify_var(v, x, theta):
    if v in theta:
        return unify(theta[v], x, theta)
    if isinstance(x, str) and x in theta:
        return unify(v, theta[x], theta)
    if occurs(v, x, theta):
        return None
    new = dict(theta)
    new[v] = x
    return new

if __name__ == "__main__":
    tests = [("Knows(John,x)", "Knows(John,Jane)"),
             ("Knows(John,x)", "Knows(y,Bill)"),
             ("Knows(John,x)", "Knows(y,Mother(y))"),
             ("Knows(John,x)", "Knows(x,Elizabeth)"),
             ("Eats(x,Apple)", "Eats(Riya,y)"),
             ("P(x,F(x))", "P(F(y),y)"),
             ("Likes(x,y)", "Hates(x,y)")]
    for a, b in tests:
        theta = unify(parse(a), parse(b), {})
        if theta is None:
            result = "FAIL"
        else:
            result = "{" + ", ".join(f"{tstr(subst(v, theta))}/{v}" for v in sorted(theta)) + "}"
        print(f"{a:20} , {b:22} -> {result}")
