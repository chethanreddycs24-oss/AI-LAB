# Program 8: Prove a query by RESOLUTION REFUTATION (propositional logic)
# KB in English: If it rains the ground is wet. If the ground is wet the match is cancelled. It rains.
# KB in CNF    : (~Rain v Wet) ^ (~Wet v Cancelled) ^ (Rain)      Query: Cancelled

def neg(lit):
    return lit[1:] if lit.startswith("~") else "~" + lit

def fmt(clause):
    return "{ " + ", ".join(sorted(clause)) + " }" if clause else "{ } (EMPTY CLAUSE)"

def resolve(c1, c2):
    resolvents = []
    for lit in sorted(c1):
        if neg(lit) in c2:                  # complementary pair found
            r = (c1 - {lit}) | (c2 - {neg(lit)})
            if not any(neg(x) in r for x in r):     # skip tautologies
                resolvents.append(frozenset(r))
    return resolvents

def pl_resolution(kb, query):
    clauses = [frozenset(c) for c in kb]
    clauses.append(frozenset({neg(query)}))         # add NOT(query) to the KB
    print("Clauses (KB + negated query):")
    for i, c in enumerate(clauses, 1):
        print(f"  {i}. {fmt(c)}")
    print("Resolution steps:")
    while True:
        new = []
        for i in range(len(clauses)):
            for j in range(i + 1, len(clauses)):
                for r in resolve(clauses[i], clauses[j]):
                    if r in clauses or r in new:
                        continue
                    print(f"  {fmt(clauses[i])} + {fmt(clauses[j])} => {fmt(r)}")
                    if not r:
                        return True             # empty clause: contradiction
                    new.append(r)
        if not new:
            return False                        # nothing new: cannot prove
        clauses.extend(new)

if __name__ == "__main__":
    KB = [{"~Rain", "Wet"}, {"~Wet", "Cancelled"}, {"Rain"}]
    for q in ["Cancelled", "Sunny"]:
        print(f"\n=== Query: {q} ===")
        proved = pl_resolution(KB, q)
        print("RESULT:", "Query PROVED (KB entails it)" if proved else "Query CANNOT be proved")
