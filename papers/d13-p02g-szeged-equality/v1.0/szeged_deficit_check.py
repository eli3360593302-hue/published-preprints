from itertools import combinations

def extend(G, S):
    n = len(G)
    return tuple(r | (((S >> i) & 1) << n)
                 for i, r in enumerate(G)) + (S,)

def gap(G):
    n = len(G)
    d = [[0 if i == j else 1 if (G[i] >> j) & 1 else n
          for j in range(n)] for i in range(n)]
    for k in range(n):
        for row in d:
            h = row[k]
            for i, w in enumerate(d[k]):
                if row[i] > h + w:
                    row[i] = h + w
    ans = 0
    for i, j in combinations(range(n), 2):
        ans -= d[i][j]
        if d[i][j] == 1:
            x = y = 0
            for a, b in zip(d[i], d[j]):
                x += a < b
                y += a > b
            ans += x*y
    return ans

def iso(G, H):
    n = len(G)
    if sorted(map(int.bit_count, G)) != sorted(map(int.bit_count, H)):
        return False
    J = sorted(range(n), key=lambda i: G[i].bit_count())
    opts = [[j for j in range(n)
             if G[i].bit_count() == H[j].bit_count()] for i in J]
    def rec(p):
        if len(p) == n:
            return True
        i = J[len(p)]
        for j in opts[len(p)]:
            if j in p:
                continue
            if all((((G[i] >> J[a]) ^ (H[j] >> b)) & 1) == 0
                   for a, b in enumerate(p)) and rec(p + [j]):
                return True
        return False
    return rec([])

def add(L, H):
    if not any(iso(G, H) for G in L):
        L.append(H)

def five():
    return tuple((1 << ((i+1) % 5)) + (1 << ((i-1) % 5))
                 for i in range(5))

def exc(G):
    n = len(G)
    D = sorted(map(int.bit_count, G))
    return (D == [n-1]*n
            or D == sorted([2] + [n-1]*2 + [n-2]*(n-3))
            or D == [n-2]*2 + [n-1]*(n-2))

L = [(6, 5, 3)]
expected = [(4, 2), (21, 6), (126, 16), (691, 14),
            (1286, 8), (1453, 10), (3465, 13)]
for n in range(4, 11):
    N = [five()] if n == 5 else []
    tested = 0
    for G in L:
        for S in range(1 << (n-1)):
            if S.bit_count() < 2:
                continue
            if not any(((S >> v) & 1) and not (S & ~(G[v] | (1 << v)))
                       for v in range(n-1)):
                continue
            H = extend(G, S)
            tested += 1
            g = gap(H)
            if g < 2*n or (n == 10 and g == 2*n):
                add(N, H)
    L = N
    assert (tested, len(L)) == expected[n-4]
    if 6 <= n <= 9:
        assert all(gap(G) >= 2*n-4 or exc(G) for G in L)
    if n == 10:
        assert all(gap(G) == 20 or exc(G) for G in L)
    if 6 <= n <= 10:
        print(n, tested, len(L), min(gap(G) for G in L if not exc(G)))

def make_graph(n, edges):
    G = [0]*n
    for i, j in edges:
        G[i] |= 1 << j
        G[j] |= 1 << i
    return tuple(G)

def spor(i, j):
    edges = [(0, x) for x in range(1, 10)]
    edges += list(combinations(range(1, i+1), 2))
    edges += list(combinations(range(10-j, 10), 2))
    edges += [(a, a+1) for a in range(i, 10-j)]
    return make_graph(10, edges)

pairs = [(i, j) for i in range(2, 5) for j in range(i, 9-i)] + [(2, 7)]
templates = [spor(i, j) for i, j in pairs]
assert all(gap(H) == 20 for H in templates)
assert all(any(iso(G, H) for H in templates) for G in L if gap(G) == 20)
assert sum(gap(G) == 20 for G in L) == 10
print(pairs)
