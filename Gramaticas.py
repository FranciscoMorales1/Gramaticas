from collections import defaultdict

EPS = "ε"
EOI = "$"

def is_nonterminal(sym, G):
    return sym in G

def compute_first(G):
    FIRST = defaultdict(set)
    for A, prods in G.items():
        for prod in prods:
            if prod == [EPS]:
                FIRST[A].add(EPS)
    changed = True
    while changed:
        changed = False
        for A, prods in G.items():
            for prod in prods:
                prev = len(FIRST[A])
                all_epsilon = True
                for X in prod:
                    if not is_nonterminal(X, G):
                        FIRST[A].add(X)
                        all_epsilon = False
                        break
                    FIRST[A] |= (FIRST[X] - {EPS})
                    if EPS not in FIRST[X]:
                        all_epsilon = False
                        break
                if all_epsilon:
                    FIRST[A].add(EPS)
                if len(FIRST[A]) > prev:
                    changed = True
    return FIRST

def first_of_seq(seq, G, FIRST):
    result, all_epsilon = set(), True
    for X in seq:
        if not is_nonterminal(X, G):
            result.add(X)
            all_epsilon = False
            break
        result |= (FIRST[X] - {EPS})
        if EPS not in FIRST[X]:
            all_epsilon = False
            break
    if all_epsilon:
        result.add(EPS)
    return result

def compute_follow(G, FIRST, start):
    FOLLOW = defaultdict(set)
    FOLLOW[start].add(EOI)
    changed = True
    while changed:
        changed = False
        for A, prods in G.items():
            for prod in prods:
                for i, B in enumerate(prod):
                    if not is_nonterminal(B, G):
                        continue
                    beta = prod[i+1:]
                    first_beta = first_of_seq(beta, G, FIRST)
                    before = len(FOLLOW[B])
                    FOLLOW[B] |= (first_beta - {EPS})
                    if not beta or EPS in first_beta:
                        FOLLOW[B] |= FOLLOW[A]
                    if len(FOLLOW[B]) > before:
                        changed = True
    return FOLLOW

def build_table(G, FIRST, FOLLOW):
    table, conflicts = defaultdict(dict), []
    for A, prods in G.items():
        for prod in prods:
            first = first_of_seq(prod, G, FIRST)
            for a in first - {EPS}:
                if a in table[A]:
                    conflicts.append((A, a))
                table[A][a] = prod
            if EPS in first:
                for b in FOLLOW[A]:
                    if b in table[A]:
                        conflicts.append((A, b))
                    table[A][b] = prod
    return table, conflicts

def run(G, start):
    FIRST = compute_first(G)
    FOLLOW = compute_follow(G, FIRST, start)
    table, conflicts = build_table(G, FIRST, FOLLOW)
    print("FIRST:")
    for nt in G:
        print(f"  {nt}: {FIRST[nt]}")
    print("\nFOLLOW:")
    for nt in G:
        print(f"  {nt}: {FOLLOW[nt]}")
    print("\nPREDICTIVE TABLE:")
    for A in table:
        for t, prod in table[A].items():
            print(f"  M[{A}, {t}] = {A} → {' '.join(prod)}")
    if conflicts:
        print("\nConflicts:", conflicts)
    else:
        print("\nNo conflicts, grammar is LL(1).")

# ---------------------------
# Gramática G1 (ejercicio 1)
# ---------------------------
G1 = {
    "S": [["A", "uno", "B", "C"], ["S", "dos"]],
    "A": [["B", "C", "D"], ["A", "tres"], [EPS]],
    "B": [["D", "cuatro", "C", "tres"], [EPS]],
    "C": [["cinco", "D", "B"], [EPS]],
    "D": [["seis"], [EPS]],
}

# ---------------------------
# Gramática G2 (ejercicio 2)
# ---------------------------
G2 = {
    "S": [["A", "B", "uno"]],
    "A": [["dos", "B"], [EPS]],
    "B": [["C", "D"], ["tres"], [EPS]],
    "C": [["cuatro", "A", "B"], ["cinco"]],
    "D": [["seis"], [EPS]],
}

if __name__ == "__main__":
    print("=== Gramática G1 ===")
    run(G1, "S")
    print("\n=== Gramática G2 ===")
    run(G2, "S")
