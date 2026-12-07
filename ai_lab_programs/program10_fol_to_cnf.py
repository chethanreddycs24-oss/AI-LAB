# Program 10: Convert a First-Order Logic sentence into Conjunctive Normal Form (CNF)
import itertools

# ---- building blocks: formulas are nested tuples ------------------------------------------
def P(name, *args): return ("pred", name) + args
def Not(a): return ("not", a)
def And(a, b): return ("and", a, b)
def Or(a, b): return ("or", a, b)
def Imp(a, b): return ("imp", a, b)
def Iff(a, b): return ("iff", a, b)
def Forall(v, f): return ("forall", v, f)
def Exists(v, f): return ("exists", v, f)

def term_str(t):
    return t if isinstance(t, str) else t[1] + "(" + ",".join(term_str(a) for a in t[2:]) + ")"

def fstr(f):
    op = f[0]
    if op in ("pred", "fn"): return term_str(f)
    if op == "not": return "~" + fstr(f[1])
    if op == "and": return "(" + fstr(f[1]) + " & " + fstr(f[2]) + ")"
    if op == "or":  return "(" + fstr(f[1]) + " | " + fstr(f[2]) + ")"
    if op == "imp": return "(" + fstr(f[1]) + " => " + fstr(f[2]) + ")"
    if op == "iff": return "(" + fstr(f[1]) + " <=> " + fstr(f[2]) + ")"
    return f"{op} {f[1]} " + fstr(f[2])

# ---- Step 1: eliminate => and <=> ---------------------------------------------------------
def elim(f):
    op = f[0]
    if op == "imp": return ("or", ("not", elim(f[1])), elim(f[2]))
    if op == "iff":
        a, b = elim(f[1]), elim(f[2])
        return ("and", ("or", ("not", a), b), ("or", ("not", b), a))
    if op in ("and", "or"): return (op, elim(f[1]), elim(f[2]))
    if op == "not": return ("not", elim(f[1]))
    if op in ("forall", "exists"): return (op, f[1], elim(f[2]))
    return f

# ---- Step 2: move negation inwards (De Morgan, quantifier duality) ------------------------
def nnf(f):
    op = f[0]
    if op == "not":
        g = f[1]; gop = g[0]
        if gop == "not": return nnf(g[1])
        if gop == "and": return ("or", nnf(("not", g[1])), nnf(("not", g[2])))
        if gop == "or": return ("and", nnf(("not", g[1])), nnf(("not", g[2])))
        if gop == "forall": return ("exists", g[1], nnf(("not", g[2])))
        if gop == "exists": return ("forall", g[1], nnf(("not", g[2])))
        return f
    if op in ("and", "or"): return (op, nnf(f[1]), nnf(f[2]))
    if op in ("forall", "exists"): return (op, f[1], nnf(f[2]))
    return f

# ---- Step 3: standardise variables apart --------------------------------------------------
def sub_term(t, m):
    if isinstance(t, str):
        return m.get(t, t)
    return (t[0], t[1]) + tuple(sub_term(a, m) for a in t[2:])

def standardize(f, m=None):
    m = m or {}
    op = f[0]
    if op in ("forall", "exists"):
        new = f"{f[1]}{next(_vc)}"
        m2 = dict(m); m2[f[1]] = new
        return (op, new, standardize(f[2], m2))
    if op in ("and", "or"): return (op, standardize(f[1], m), standardize(f[2], m))
    if op == "not": return ("not", standardize(f[1], m))
    return sub_term(f, m)

# ---- Step 4: Skolemisation (remove EXISTS) ------------------------------------------------
def skolemize(f, univ=(), m=None):
    m = m or {}
    op = f[0]
    if op == "forall":
        return ("forall", f[1], skolemize(f[2], univ + (f[1],), m))
    if op == "exists":
        name = f"SK{next(_sc)}"
        term = name if not univ else ("fn", name) + univ    # constant or Skolem function
        m2 = dict(m); m2[f[1]] = term
        return skolemize(f[2], univ, m2)
    if op in ("and", "or"): return (op, skolemize(f[1], univ, m), skolemize(f[2], univ, m))
    if op == "not": return ("not", skolemize(f[1], univ, m))
    return sub_term(f, m)

# ---- Step 5: drop universal quantifiers, Step 6: distribute OR over AND -------------------
def drop(f):
    if f[0] == "forall": return drop(f[2])
    if f[0] in ("and", "or"): return (f[0], drop(f[1]), drop(f[2]))
    return f

def distribute(f):
    if f[0] == "and":
        return ("and", distribute(f[1]), distribute(f[2]))
    if f[0] == "or":
        a, b = distribute(f[1]), distribute(f[2])
        if a[0] == "and": return ("and", distribute(("or", a[1], b)), distribute(("or", a[2], b)))
        if b[0] == "and": return ("and", distribute(("or", a, b[1])), distribute(("or", a, b[2])))
        return ("or", a, b)
    return f

def conjuncts(f): return conjuncts(f[1]) + conjuncts(f[2]) if f[0] == "and" else [f]
def disjuncts(f): return disjuncts(f[1]) + disjuncts(f[2]) if f[0] == "or" else [f]

def to_cnf(f):
    global _vc, _sc
    _vc, _sc = itertools.count(1), itertools.count(1)
    print("Original              :", fstr(f))
    f = elim(f);        print("1. Remove =>, <=>     :", fstr(f))
    f = nnf(f);         print("2. Move ~ inwards     :", fstr(f))
    f = standardize(f); print("3. Standardise vars   :", fstr(f))
    f = skolemize(f);   print("4. Skolemise (no E)   :", fstr(f))
    f = drop(f);        print("5. Drop 'forall'      :", fstr(f))
    f = distribute(f);  print("6. Distribute | over &:", fstr(f))
    print("CNF clauses:")
    for i, c in enumerate(conjuncts(f), 1):
        print(f"  C{i}: " + " | ".join(fstr(l) for l in disjuncts(c)))

if __name__ == "__main__":
    print("--- Example 1: Every person has a heart ---")
    to_cnf(Forall("x", Imp(P("Person", "x"),
                           Exists("y", And(P("Heart", "y"), P("Has", "x", "y"))))))
    print("\n--- Example 2: Everyone who loves all animals is loved by someone ---")
    to_cnf(Forall("x", Imp(Forall("y", Imp(P("Animal", "y"), P("Loves", "x", "y"))),
                           Exists("y", P("Loves", "y", "x")))))
