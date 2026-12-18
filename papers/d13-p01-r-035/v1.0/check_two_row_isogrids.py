"""Exact starter witnesses and small exclusions for 2-by-n digit isogrids."""
from fractions import Fraction
from itertools import permutations

# n, target, extensible by simultaneous 1?, top, bottom, top ops, bottom ops
DATA = """
3 2 Y 6,5,2 4,3,1 -* -+
4 2 Y 8,7,4,3 6,5,2,1 -+- -^+
3 3 N 5,4,6 2,1,3 +- -*
4 3 Y 8,7,6,3 5,4,2,1 -^* -*+
5 3 N 10,9,8,6,4 7,3,5,2,1 -^+- +/^-
6 3 Y 11,10,5,3,12,9 8,7,2,1,4,6 -^^*- -^^-+
8 3 Y 16,15,14,9,6,4,10,8 13,12,11,3,2,1,7,5 -^^^^+- -^^^^+-
4 4 Y 7,6,8,5 3,2,4,1 -+- -*^
5 4 Y 10,9,7,8,4 6,5,3,2,1 -^^* -^++
6 4 Y 11,10,9,4,12,8 7,6,5,1,3,2 -^^*- -^^-^
7 4 Y 14,13,11,6,5,12,8 10,9,7,2,1,3,4 -^^^*- -^^^^*
5 5 Y 10,9,8,7,6 5,4,3,2,1 --/+ -*+^
6 5 Y 12,11,10,8,9,5 7,6,2,3,4,1 -^^^* -^^*+
7 5 Y 14,13,12,10,3,11,4 9,8,7,5,2,6,1 -^^^^+ -^^^*-
13 5 Y 24,23,25,20,16,15,14,13,12,10,6,26,22 19,18,5,4,11,3,9,8,7,2,1,21,17 -^^^^^^^^^+- -^^^^^^^^^+-
14 5 Y 28,27,26,24,18,17,16,15,14,8,7,6,25,20 23,22,21,19,13,12,11,10,9,3,2,1,5,4 -^^^^^^^^^^*- -^^^^^^^^^^^+
6 6 Y 12,11,8,10,9,7 6,5,2,4,3,1 -^-/+ -^*+-
7 6 Y 14,13,12,10,9,11,6 8,7,2,4,3,5,1 -^^^^* -^^^*+
9 6 Y 17,16,15,14,13,5,4,18,12 11,10,9,8,7,1,2,3,6 -^^^^^*- -^^^^^^*
14 6 Y 28,27,26,25,23,18,16,15,14,13,12,11,24,6 22,21,20,19,17,3,10,9,8,7,2,5,4,1 -^^^^^^^^^^^* -^^^^^^^^^^++
16 6 Y 32,31,30,28,27,20,19,18,17,16,15,12,8,7,29,24 26,25,5,22,21,14,13,3,11,10,9,6,2,1,23,4 -^^^^^^^^^^^^+- -^^^^^^^^^^^^+/
17 6 Y 34,33,32,31,30,22,21,20,19,17,12,10,9,8,7,29,24 28,27,26,25,5,16,15,14,13,11,6,4,3,2,1,23,18 -^^^^^^^^^^^^^+- -^^^^^^^^^^^^^+-
3 -1 N 3,5,1 4,6,2 -+ -/
4 -1 N 7,5,3,1 8,6,4,2 --^ --/
5 -1 N 9,7,3,5,1 10,8,4,6,2 --^^ -+/-
6 -1 N 11,9,7,5,3,1 12,10,8,6,4,2 --/^^ ---/+
4 -2 Y 6,5,2,1 8,7,4,3 --- -^-
6 -3 Y 9,8,2,1,7,3 12,11,5,4,10,6 -^^-+ -^^-+
4 -4 Y 3,2,4,1 7,6,8,5 --- -^-
5 -5 Y 5,4,3,2,1 10,9,8,7,6 --*- -^^-
6 -6 Y 6,5,2,4,3,1 12,11,8,10,9,7 -^--^ -^^^-
3 7 N 5,4,6 2,3,1 -+ ^-
"""


def apply(x, op, y):
    if op == "+": return x + y
    if op == "-": return x - y
    if op == "*": return x * y
    if op == "/": return x / y
    assert op == "^"
    return x ** y


def line(word):
    values = {Fraction(word[0])}
    for d in word[1:]:
        values = {apply(x, op, d) for x in values for op in "+-*/^"}
    return values


def read_row(word, ops, target, extend):
    assert len(word) == len(ops) + 1
    x = Fraction(word[0])
    for i, (op, y) in enumerate(zip(ops, word[1:])):
        x = apply(x, op, y)
        if i == 0 and extend:
            assert x == 1
    assert x == target


def has_matching(unused, target):
    if not unused:
        return True
    a = max(unused)
    for b in unused - {a}:
        if target in line((a, b)) or target in line((b, a)):
            if has_matching(unused - {a, b}, target):
                return True
    return False


found = set()
for data in DATA.strip().splitlines():
    size, value, flag, top, bottom, left, right = data.split()
    n, t = int(size), int(value)
    x, y = [list(map(int, row.split(","))) for row in (top, bottom)]
    assert len(x) == len(y) == n and sorted(x + y) == list(range(1, 2*n + 1))
    assert all(t in line(col) for col in zip(x, y))
    read_row(x, left, t, flag == "Y")
    read_row(y, right, t, flag == "Y")
    found.add((n, t, flag))

for t, widths in [(2, [3, 4]), (3, [4, 6, 8]), (4, [4, 5, 6, 7]),
                  (5, [5, 6, 7, 13, 14]), (6, [6, 7, 9, 14, 16, 17])]:
    assert all((w, t, "Y") in found for w in widths)
for t, w in [(2, 4), (3, 6), (4, 4), (5, 5), (6, 6)]:
    assert (w, -t, "Y") in found
for w, t in [(3, 3), (5, 3), (3, 7)] + [(i, -1) for i in range(3, 7)]:
    assert (w, t, "N") in found
print("starters", len(found))
for n, t in [(8, 5), (9, 5), (8, 6), (10, 6), (11, 6)]:
    assert not has_matching(set(range(1, 2*n+1)), t)
    print("no matching", n, t)
for a,b,c,d in permutations(range(1, 5)):
    assert not (line((a,b)) & line((c,d)) & line((a,c)) & line((b,d)))
for a in permutations(range(1, 4)):
    assert -3 not in line(a) or -3 not in line(tuple(x+3 for x in a))
print("no 2x2, no -3 at width 3")

