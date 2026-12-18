from collections import defaultdict
from fractions import Fraction
from functools import cache
from math import comb


def mult(m, b, n, e):
    if min(m, b, n, e) < 0 or b + n + e > m:
        return 0
    return comb(m, b) * comb(m-b, n) * comb(m-b-n, e)


def add(result, poly, shift, scale):
    for degree, coefficient in poly.items():
        result[degree+shift] += coefficient*scale


@cache
def pgf(h, b, n, e):
    """e=1 returns the unsuccessful PGF; e=0 returns internal and successful."""
    assert 0 <= b+n+e <= 2**h and min(b, n, e) >= 0 and e <= 1
    if n == 0:
        return {0: Fraction(1)} if e else ({0: Fraction(1)}, {})
    if h == 0:
        return {0: Fraction(1)}, {1: Fraction(1)}
    half = 2**(h-1)
    denom = mult(2*half, b+1, n-1, e)
    path, depth, failure = defaultdict(Fraction), defaultdict(Fraction), defaultdict(Fraction)
    for i in range(b+2):
        for j in range(n):
            for q in range(e+1):
                left = (h-1, i, j, q)
                right = (h-1, b+1-i, n-1-j, e-q)
                count = mult(half, *left[1:]) * mult(half, *right[1:])
                if not count:
                    continue
                w = Fraction(count, denom)
                if e:
                    add(failure, pgf(*(left if q else right)), 1, w)
                else:
                    p0, d0 = pgf(*left)
                    p1, d1 = pgf(*right)
                    depth[1] += w
                    add(depth, d0, 1, w)
                    add(depth, d1, 1, w)
                    for a, c0 in p0.items():
                        for b1, c1 in p1.items():
                            path[n-1+a+b1] += w*c0*c1
    return dict(failure) if e else (dict(path), dict(depth))


if __name__ == "__main__":
    for n in range(2, 6):
        unsuccessful = pgf(n, 0, n, 1)
        path, costs = pgf(n, 0, n, 0)
        successful = {i: p/n for i, p in costs.items()}
        assert all(sum(pgf_.values()) == 1 for pgf_ in (unsuccessful, path, successful))
        print(n, *(sorted((i, str(p)) for i, p in pgf_.items())
                   for pgf_ in (unsuccessful, successful, path)))
