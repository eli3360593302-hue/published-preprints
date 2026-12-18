from itertools import product

T = set(product((-1, 0, 1), repeat=6))
zero = (0,) * 6
w = (122, 288, 394, 460, 508, 619)
v = (-1, -1, 0, 1, 0, 0)

def neg(a):
    return tuple(-x for x in a)

def score(a):
    return sum(x * y for x, y in zip(w, a))

def legal_sums(S):
    out = set()
    for a in S:
        for b in S:
            t = tuple(x + y for x, y in zip(a, b))
            if t in T:
                out.add(t)
    return out

C0 = {t for t in T if score(t) > 0}
assert v in C0
C = (C0 - {v}) | {neg(v)}
assert zero not in C and len(C) == 364
assert C.isdisjoint({neg(t) for t in C})
assert all(tuple(int(j == i) for j in range(6)) in C
           for i in range(6))

D = legal_sums(C)
assert D <= C
I = sorted(C - D)
assert I == [
    (-1, -1,  1, -1,  1,  0),
    (-1,  0, -1,  1, -1,  1),
    (-1,  1,  0,  1,  0, -1),
    ( 0, -1,  0,  1,  1, -1),
    ( 0, -1,  1,  1, -1,  0),
    ( 1, -1, -1,  1, -1,  1),
    ( 1,  1,  0, -1,  0,  0),
]
assert tuple(sum(I[i][j] for i in (0, 2, 5, 6))
             for j in range(6)) == zero

S = set(I)
sizes = [len(S)]
for _ in range(8):
    S = S | legal_sums(S)
    sizes.append(len(S))
assert sizes == [7, 10, 15, 25, 51, 100, 191, 312, 364]
assert S == C
