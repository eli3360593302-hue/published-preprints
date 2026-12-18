"""Exact small rational comparisons used for the rank-four modal threshold."""
from fractions import Fraction as Q
from math import factorial


def survival_bounds(c):
    even = sum(((-c)**j / factorial(j) for j in range(31)), Q(0))
    odd = even - c**31 / factorial(31)
    cubic = 1 + c + c*c/2 + c**3/6
    return odd*cubic, even*cubic


def absent(n):
    h = sum((Q(1, j) for j in range(1, n)), Q(0))
    h2 = sum((Q(1, j*j) for j in range(1, n)), Q(0))
    return (1 + h + (h*h - h2)/2)/n


def check():
    c = Q(0)
    previous = (Q(1), Q(1))
    bounds = []
    for k in range(1, 5):
        c += Q(1, k)
        current = survival_bounds(c)
        bounds.append((previous[0] - current[1], previous[1] - current[0]))
        previous = current

    # Leave a spare decimal place around each cited bound.
    assert Q(48479, 10**6) < bounds[2][0] < bounds[2][1] < Q(48482, 10**6)
    assert all(bounds[k - 1][1] < Q(47, 1000) for k in (1, 2, 4))
    assert Q(48503, 10**6) < absent(666) < Q(48504, 10**6)
    assert Q(48448, 10**6) < absent(667) < Q(48449, 10**6)
    assert sum((Q(11, 10)**k/k for k in range(1, 21)), Q(0)) < 8
    assert Q(10, 11)**10 < Q(1, 2)
    print("PASS: rational limit, missing-rank, and geometric tail bounds.")


if __name__ == "__main__":
    check()
