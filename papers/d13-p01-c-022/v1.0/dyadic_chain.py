#!/usr/bin/env python3
"""Generate or check exact isolating brackets for singleton-321 big descents."""
from fractions import Fraction
from pathlib import Path
import argparse
import json


def rows(bound):
    # Coefficients of sqrt(1-4cz+4z^2), by its first-order differential equation.
    radicals = [[1], [0, -2]]
    for m in range(2, bound + 2):
        source = [0] + [(4*m - 6)*a for a in radicals[-1]]
        for j, a in enumerate(radicals[-2]):
            source[j] -= 4*(m - 3)*a
        assert all(a % m == 0 for a in source)
        radicals.append([a//m for a in source])

    homogeneous = []
    reduced = []
    for n in range(bound + 1):
        right = [-a for a in radicals[n+1]]
        if n == 1:
            right[0] -= 2
        assert all(a % 2 == 0 for a in right)
        rhs = [a//2 for a in right]
        if n >= 1:
            for j, a in enumerate(homogeneous[n-1]):
                rhs[j] += 2*a
        if n >= 3:
            for j, a in enumerate(homogeneous[n-3]):
                rhs[j] -= a
        assert rhs[0] == 0
        p = rhs[1:]
        assert all(a == 0 for a in p[1-n%2::2])
        homogeneous.append(p)
        reduced.append(p[n%2::2])
    assert reduced[3] == [-2, 5] and reduced[4] == [1, -10, 14]
    return reduced


def sign(polynomial, x):
    # Evaluate the numerator after multiplying by the denominator^degree.
    a, b = x.numerator, x.denominator
    assert b & (b - 1) == 0
    shift = b.bit_length() - 1
    value = polynomial[-1]
    for j, c in enumerate(reversed(polynomial[:-1]), start=1):
        value = a*value + (c << (j*shift))
    return (value > 0) - (value < 0)


def narrow(polynomial, interval, left_sign, width, companion=None, companion_sign=None):
    left, right = interval
    assert sign(polynomial, left) == left_sign
    assert sign(polynomial, right) == -left_sign
    # All endpoints live on one common dyadic grid. Unrestricted Fraction
    # midpoints would inherit denominators from earlier rows unnecessarily.
    grid = 1 << 128
    assert grid % left.denominator == 0 and grid % right.denominator == 0
    left_index = left.numerator * (grid // left.denominator)
    right_index = right.numerator * (grid // right.denominator)
    while left_index < right_index:
        if right - left <= width and (
            companion is None or (
                sign(companion, left) == companion_sign
                and sign(companion, right) == companion_sign
            )
        ):
            return left, right
        middle_index = (left_index + right_index) // 2
        if middle_index == left_index:
            break
        middle = Fraction(middle_index, grid)
        value = sign(polynomial, middle)
        if value == 0:
            if companion is not None:
                assert sign(companion, middle) == companion_sign
            return middle, middle
        if value == left_sign:
            left = middle
            left_index = middle_index
        else:
            assert value == -left_sign
            right = middle
            right_index = middle_index
    raise ArithmeticError("128-bit dyadic grid exhausted")


def initial_row(polynomial):
    return [narrow(polynomial, (Fraction(0), Fraction(1)), -1, Fraction(1, 2**24))]


def make(bound, destination):
    polys = rows(bound)
    boxes = initial_row(polys[3])
    transcript = []
    width = Fraction(1, 2**24)
    for n in range(3, bound):
        p, nxt = polys[n], polys[n+1]
        slots = []
        for i, interval in enumerate(boxes, start=1):
            before = (-1)**(n//2 - i + 1)
            left, right = interval
            if left == right:
                assert sign(p, left) == 0
                assert sign(nxt, left) == before
                slots.append((left, right))
            else:
                slots.append(narrow(p, interval, before, width, nxt, before))
        transcript.append(
            [n, [[a.numerator, a.denominator, b.numerator, b.denominator] for a, b in slots]]
        )
        cuts = [(u[1], v[0]) for u, v in zip(slots, slots[1:])]
        if n % 2:
            cuts.insert(0, (Fraction(0), slots[0][0]))
        cuts.append((slots[-1][1], Fraction(1)))
        boxes = []
        for i, interval in enumerate(cuts, start=1):
            before = (-1)**((n+1)//2 - i + 1)
            boxes.append(narrow(nxt, interval, before, width))
        if n % 25 == 0:
            print(f"built through n={n}", flush=True)
    destination.write_text(json.dumps(transcript, separators=(",", ":"))+"\n", encoding="utf8")
    check(bound, destination)


def check(bound, source):
    polys = rows(bound)
    transcript = json.loads(source.read_text(encoding="utf8"))
    assert len(transcript) == bound - 3
    total = 0
    endpoint_signs = 0
    for n, record in enumerate(transcript, start=3):
        size, intervals = record
        assert size == n and len(intervals) == n//2
        p, nxt = polys[n], polys[n+1]
        assert len(p) == n//2+1 and len(nxt) == (n+1)//2+1
        assert p[-1] > 0 and nxt[-1] > 0
        assert sign(nxt, Fraction(0)) == (-1)**((n+1)//2)
        assert sign(nxt, Fraction(1)) == 1
        previous = Fraction(0)
        for i, (a, b, c, d) in enumerate(intervals, start=1):
            left, right = Fraction(a, b), Fraction(c, d)
            assert previous < left <= right < 1, (n, i)
            before = (-1)**(n//2 - i + 1)
            assert sign(p, left) == (before if left != right else 0), (n, i)
            assert sign(p, right) == (-before if left != right else 0), (n, i)
            assert sign(nxt, left) == sign(nxt, right) == before, (n, i)
            previous = right
            total += 1
            endpoint_signs += 4
    print(f"PASS n=3..{bound-1}; {total} strict root brackets; {endpoint_signs} exact signs", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("mode", choices=["make", "verify"])
    parser.add_argument("bound", type=int)
    parser.add_argument("path", type=Path)
    args = parser.parse_args()
    assert args.bound >= 4
    if args.mode == "make":
        make(args.bound, args.path)
    else:
        check(args.bound, args.path)
