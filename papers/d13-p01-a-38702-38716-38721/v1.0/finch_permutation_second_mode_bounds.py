"""Exact small coefficient comparisons for the second-shortest cycle."""
from fractions import Fraction as Q
from math import factorial


def short_count_series(k, limit):
    if k == 0:
        return [Q(1)] + [Q(0)] * limit
    coeff = [Q(1)]
    for m in range(1, limit + 1):
        coeff.append(-sum(coeff[m-j] for j in range(1, min(k, m)+1))/m)
    return [coeff[m] + sum((coeff[m-j]/j for j in range(1, min(k, m)+1)), Q(0))
            for m in range(limit+1)]


def limit_survival(s):
    upper = sum(((-s)**j/factorial(j) for j in range(21)), Q(0))
    lower = upper - s**21/factorial(21)
    return (1+s)*lower, (1+s)*upper


def check():
    short = [short_count_series(k, 31) for k in range(4)]
    for n in range(5, 32):
        masses = [sum(short[k-1][:n+1]) - sum(short[k][:n+1]) for k in range(1, 4)]
        assert masses[0] > max(masses[1:]), (n, masses)
    survival = [limit_survival(s) for s in (Q(0), Q(1), Q(3, 2), Q(11, 6))]
    assert survival[0][0]-survival[1][1] > Q(264, 1000)
    assert all(survival[k-1][1]-survival[k][0] < Q(18, 100) for k in (2, 3))
    assert 2**10 * Q(2, 3)**33 < Q(2, 1000)
    print("PASS: exact short-size comparisons through n=31 and uniform-limit constants.")


if __name__ == "__main__":
    check()
