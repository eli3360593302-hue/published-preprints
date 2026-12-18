"""Exact finite checks for Gałązka–Szymański's model N covariance bound."""
from fractions import Fraction as Q
from math import comb

def check_shallow_depths():
    """For h <= 6, sum the positive correction through a fixed time."""
    levels = 6
    cutoff = 320
    pair = [[Q(int(i == j == 0)) for j in range(levels)] for i in range(levels)]
    diagonal = [Q(int(i == 0)) for i in range(levels)]
    correction = [Q(0) for _ in range(levels + 1)]
    for m in range(1, cutoff + 1):
        for h in range(1, levels + 1):
            correction[h] += sum(
                pair[i][j] for i in range(h) for j in range(h)
            ) / (m * m * (m + 1) * (m + 1))

        following = [row.copy() for row in pair]
        for i in range(levels):
            for j in range(levels):
                if i > 0:
                    following[i][j] += pair[i - 1][j] / m
                if j > 0:
                    following[i][j] += pair[i][j - 1] / m
                if i == j and i > 0:
                    following[i][j] += Q(m + 1, 2 * m) * diagonal[i - 1]
        pair = following
        diagonal = [
            diagonal[i] + (diagonal[i - 1] / (2 * m) if i > 0 else 0)
            for i in range(levels)
        ]

    for h in range(1, levels + 1):
        lower = correction[h] - Q(2, 3) + Q(1, 2**h)
        assert lower > 0, h
        print(f"h={h:2d} exact lower bound > {lower.numerator * 10**8 // lower.denominator}/10^8")

def check_middle_depths():
    """Compare a positive coefficient lower bound to the signed tail bound."""
    cutoff = 16
    for h in range(7, 21):
        upper = sum(Q(8, a**(h + 1) * (a + 2)) for a in range(3, cutoff + 1))
        upper += Q(8, (h + 1) * cutoff**(h + 1))
        upper -= sum(Q(4, (2 * a)**h * a * (a + 1)) for a in range(2, cutoff + 1))
        lower = Q(0)
        for j in range(3, cutoff + 1):
            rectangle = sum(Q(comb(i + k, i), j**(i + k)) for i in range(h) for k in range(h))
            joint_tail = Q(j, j - 2) * (2 * Q(1, (j - 1)**h) - 1) + rectangle
            lower += Q(j - 2, j * j * (j - 1)) * joint_tail
        gap = lower - upper
        assert gap > 0, h
        print(f"h={h:2d} ratio lower/upper > {lower * 1000 // upper}/1000")

    assert Q(comb(42, 21), 18 * 3**21) > Q(7, 3)
    print("h=21 exact base for the analytic comparison above 20: PASS")

if __name__ == "__main__":
    check_shallow_depths()
    check_middle_depths()

