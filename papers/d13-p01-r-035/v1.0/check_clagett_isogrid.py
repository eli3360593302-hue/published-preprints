"""Clagett: all layouts below 12 cells, up to transposing the shape."""
from collections import defaultdict, Counter
from fractions import Fraction
from itertools import combinations, permutations


def values(line):
    states = {Fraction(line[0])}
    for a in line[1:]:
        states = {z for x in states for z in (x + a, x - a, x * a, x / a, x ** a)}
    return states


def check(height, width):
    lines = {t: values(t) for t in permutations(range(1, height * width + 1), height)}
    pairs = defaultdict(list)
    for column, vs in lines.items():
        for key in combinations(sorted(vs), 2):
            pairs[key].append(column)
    layouts = {}
    count = 0

    def visit(columns, chosen, used):
        nonlocal count
        if len(chosen) == width:
            count += 1
            rows = tuple(zip(*chosen))
            common = set.intersection(*(lines[x] for x in chosen))
            for row in rows:
                common &= lines[row] if row in lines else values(row)
            if len(common) >= 2:
                layouts[rows] = tuple(sorted(common))
            return
        for column in columns:
            if used.isdisjoint(column):
                visit(columns, chosen + [column], used.union(column))

    for candidates in pairs.values():
        if len(candidates) >= width:
            visit(candidates, [], set())
    print(height, width, count, Counter(map(len, layouts.values())))


for shape in [(2, 2), (2, 3), (2, 4), (2, 5), (3, 3)]:
    check(*shape)

