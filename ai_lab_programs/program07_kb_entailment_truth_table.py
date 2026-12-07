# Program 7: Propositional Logic - does the KB entail the query? (truth-table enumeration)
from itertools import product

def imp(a, b): return (not a) or b      # a => b
def iff(a, b): return a == b            # a <=> b

SYMBOLS = ["P", "Q", "R"]
KB = ["imp(P, Q)", "imp(Q, R)", "P"]    # KB = (P=>Q) and (Q=>R) and P

def holds(sentence, model):
    return eval(sentence, {"imp": imp, "iff": iff}, model)

def tf(x): return "T" if x else "F"

def tt_entails(kb, query, symbols):
    entails = True
    print("  " + " ".join(f"{s:^3}" for s in symbols) + "  KB  Query")
    for values in product([True, False], repeat=len(symbols)):
        model = dict(zip(symbols, values))
        kb_true = all(holds(s, model) for s in kb)
        q_true = holds(query, model)
        row = " ".join(f"{tf(v):^3}" for v in values)
        print(f"  {row}  {tf(kb_true)}   {tf(q_true)}" + ("   <- KB true" if kb_true else ""))
        if kb_true and not q_true:      # a model of KB where the query is false
            entails = False
    return entails

if __name__ == "__main__":
    print("KB:", " AND ".join(KB))
    for query in ["R", "not Q"]:
        print(f"\nQuery: {query}")
        result = tt_entails(KB, query, SYMBOLS)
        print(f"KB entails '{query}' ? {result}")
