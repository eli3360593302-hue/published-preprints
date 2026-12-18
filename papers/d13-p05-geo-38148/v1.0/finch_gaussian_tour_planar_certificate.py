"""Replay the certified planar three-edge open Gaussian tour value."""
from decimal import Decimal, localcontext
from fractions import Fraction
from math import comb

MAX_DEGREE = 60
# a_k=(-1/2)_k/k!, also (-1/2)_k/(alpha)_k at alpha=1.
weights = [Fraction(1)]
for k in range(MAX_DEGREE):
    weights.append(weights[-1] * Fraction(2 * k - 1, 2 * (k + 1)))

value = sum(
    weights[r]
    * sum(comb(r, k) * weights[k] * weights[r - k] for k in range(r + 1))
    / (4**r)
    for r in range(MAX_DEGREE + 1)
)
tail = Fraction(1, 2**MAX_DEGREE)


def atan_bracket(inverse, count):
    x = Fraction(1, inverse)
    first = sum((-1) ** k * x ** (2 * k + 1) / (2 * k + 1) for k in range(count))
    second = first + (-1) ** count * x ** (2 * count + 1) / (2 * count + 1)
    return min(first, second), max(first, second)


lo5, hi5 = atan_bracket(5, 48)
lo239, hi239 = atan_bracket(239, 20)
pi_lo, pi_hi = 16 * lo5 - 4 * hi239, 16 * hi5 - 4 * lo239
assert value > tail


def decimal(q):
    return Decimal(q.numerator) / Decimal(q.denominator)


with localcontext() as context:
    context.prec = 55
    scale = 10**16
    lower = int(decimal(pi_lo**3 * (value - tail) ** 2).sqrt() * scale)
    upper = 1 + int(decimal(pi_hi**3 * (value + tail) ** 2).sqrt() * scale)

assert Fraction(lower, scale) ** 2 < pi_lo**3 * (value - tail) ** 2
assert pi_hi**3 * (value + tail) ** 2 < Fraction(upper, scale) ** 2
print(f"{lower / scale:.15f} (display only)")
print("Exact integer endpoints at scale 10^16:", lower, upper)
