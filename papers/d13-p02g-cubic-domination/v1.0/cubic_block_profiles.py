from itertools import combinations, product

L = ('a1', 'a2', 'u10', 'u20', 'u30', 'u11', 'u21', 'u31', 'h')
R = ('u12', 'u22', 'u32', 'v1', 'v2', 'v3', 'z1', 'z2', 'z3',
     'b1', 'b2', 'p')
H = []
for i in range(1, 4):
    u0, u1, u2 = (f'u{i}{j}' for j in range(3))
    v, z = f'v{i}', f'z{i}'
    H.extend([('a1', u0), ('a2', u0), ('b1', z), ('b2', z),
              (u0, u1), (u1, u2), ('h', u1), (v, z)])
for triangle in [('u12', 'u22', 'v1'), ('u32', 'v2', 'v3')]:
    H.extend(combinations(triangle, 2))

sig = tuple(product((0, 1), repeat=3))
states = tuple(product((0, 1), repeat=2))

def tables(side, adj, boundary):
    bit = {v: 1 << i for i, v in enumerate(side)}
    nbr = {v: sum(bit[u] for u in adj[v] if u in bit) for v in side}
    cycle, dom = {}, {}
    for mask in range(1 << len(side)):
        b = {v: int(bool(mask & bit[v])) for v in side}
        a = b.get('p', 0)
        own = tuple(b[v] for v in boundary)
        base = {v: (mask & nbr[v]).bit_count() for v in side}
        size = mask.bit_count()
        for other in sig:
            count = base.copy()
            for v, n in zip(boundary, other):
                count[v] += n
            if all(not b[v] or count[v] == 2 for v in side):
                key = (own, other, a)
                cycle[key] = max(size, cycle.get(key, size))
            for e in ((0, 1) if 'p' in bit else (0,)):
                if all(count[v] + (e if v == 'p' else 0) >= 1 + b[v]
                       for v in side):
                    key = (own, other, e, a)
                    dom[key] = min(size, dom.get(key, size))
    return cycle, dom

def profile(edge):
    u, v = edge
    edges = [f for f in H if frozenset(f) != frozenset(edge)]
    edges.extend([(u, 'p'), ('p', v)])
    adj = {w: set() for w in L + R}
    for s, t in edges:
        assert s != t and t not in adj[s]
        adj[s].add(t)
        adj[t].add(s)
    assert all(len(adj[w]) == (2 if w == 'p' else 3) for w in adj)
    cut = [(s, t) for s in L for t in R if t in adj[s]]
    left, right = zip(*cut)
    assert len(cut) == len(set(left)) == len(set(right)) == 3
    lc, ld = tables(L, adj, left)
    rc, rd = tables(R, adj, right)
    c = tuple(max(lc[x, y, 0] + rc[y, x, a]
                  for x, y in product(sig, repeat=2)
                  if (x, y, 0) in lc and (y, x, a) in rc)
              for a in (0, 1))
    d = tuple(min(ld[x, y, 0, 0] + rd[y, x, e, a]
                  for x, y in product(sig, repeat=2)
                  if (x, y, 0, 0) in ld and (y, x, e, a) in rd)
              for e, a in states)
    return c, d

for edge in [('v1', 'z1'), ('u31', 'u32'), ('b1', 'z2')]:
    c, d = profile(edge)
    assert c == (12, 13) and d == (13, 14, 13, 13)
    print(edge, c, d)
