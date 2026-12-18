"""Exact transition and asymptotic data for three-coloured C_(2m)^(3)."""
from itertools import permutations, product


def compatible(pair, other):
    return all(a != b for a, b in zip(pair, other))


def normalized(state):
    first, second = state[0]
    change = {first: 0, second: 1, 3-first-second: 2}
    return "".join(str(change[c]) for pair in state for c in pair)


def build():
    pairs = list(permutations(range(3), 2))
    states = [(a, b, c) for a, b, c in product(pairs, repeat=3)
              if compatible(a, b) and compatible(b, c)]
    index = {state: i for i, state in enumerate(states)}
    swap = [index[tuple(pair[::-1] for pair in state)] for state in states]
    successors = [[index[(b, c, d)] for d in pairs
                   if compatible(a, d) and compatible(c, d)]
                  for a, b, c in states]
    for i, row in enumerate(successors):
        assert {swap[j] for j in row} == set(successors[swap[i]])
    return states, index, swap, successors


def powers(successors, end):
    size = len(successors)
    current = [[int(i == j) for j in range(size)] for i in range(size)]
    for k in range(1, end + 1):
        new = [[0] * size for _ in range(size)]
        for i, row in enumerate(current):
            for j, entry in enumerate(row):
                for dest in successors[j]:
                    new[i][dest] += entry
        yield k, new
        current = new


def chromatic_count(n):
    edges = {tuple(sorted((a, (a+d) % n))) for a in range(n) for d in (1, 3, n//2)}
    limits = [[a for a, b in edges if b == j] for j in range(n)]
    color = [-1] * n
    def extend(j):
        if j == n:
            return 1
        total = 0
        for c in range(3):
            if all(color[i] != c for i in limits[j]):
                color[j] = c
                total += extend(j+1)
        return total
    return extend(0)


def determinant(matrix):
    total = 0
    size = len(matrix)
    for cols in permutations(range(size)):
        exponent = sum(cols[i] > cols[j] for i in range(size) for j in range(i+1, size))
        term = (-1) ** exponent
        for i, pos in enumerate(cols):
            term *= matrix[i][pos]
        total += term
    return total


def main():
    states, index, swap, successors = build()
    assert len(states) == 54 and sum(map(len, successors)) == 114
    s = index[((0, 1), (1, 0), (0, 1))]
    assert swap[s] in successors[s]
    small = []
    for step, matrix in powers(successors, 13):
        if step == 8:
            assert matrix[s][s] == 77
        if step == 13:
            assert all(x > 0 for row in matrix for x in row)
            print("states", len(states), "arcs", sum(map(len, successors)),
                  "min A^13", min(min(row) for row in matrix), "returns at length 8", 77)
        if 4 <= step <= 12:
            got = sum(row[swap[i]] for i, row in enumerate(matrix))
            small.append(got)
            if step <= 9:
                assert got == chromatic_count(2 * step)
    assert small == [0, 186, 0, 930, 0, 4578, 120, 22314, 2496]
    print("m=4..12 twisted counts", small)

    classes = [("011001",), ("011002", "011021"), ("011201", "012001"),
               ("011220", "012012"), ("011221", "012002")]
    group = {key: i for i, pool in enumerate(classes) for key in pool}
    b = [[1, 2, 0, 0, 0], [0, 0, 1, 0, 1], [0, 0, 1, 1, 1],
         [0, 0, 1, 0, 0], [1, 1, 0, 0, 0]]
    for i, row in enumerate(successors):
        counts = [0] * 5
        for j in row:
            counts[group[normalized(states[j])]] += 1
        assert counts == b[group[normalized(states[i])]]
    for x in range(6):
        shifted = [[x * int(i == j) - b[i][j] for j in range(5)] for i in range(5)]
        assert determinant(shifted) == (x-1) * (x**4-x**3-2*x**2-2*x-1)
    scaled = lambda a: a**4-100*a**3-2*100**2*a**2-2*100**3*a-100**4
    assert scaled(231) < 0 < scaled(232)
    print("five classes", list(map(len, classes)), "quartic signs", scaled(231), scaled(232))


if __name__ == "__main__":
    main()
