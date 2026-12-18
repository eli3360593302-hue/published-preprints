"""Exact p=0 coefficient split for the Fibonacci-semigroup entropy proof."""
from fractions import Fraction
from itertools import product
import json
from pathlib import Path

from flint import arb, ctx, fmpq_poly

ctx.prec = 160
P = fmpq_poly([0, 1])
Q = 1 - P
S = P * Q
C = 1 - S
DEN = C * (S + 2)
M = 3


def stage_terms(start, order, factor):
    for word in product((0, 1), repeat=order):
        a, b = start
        for bit in word:
            if bit:
                a, b = (a + b) * P**2, b * S
            else:
                a, b = a * S, (a + b) * Q**2
        a, b = (a + b) * Q**2 + S * a, (a + b) * P**2 + S * b
        yield factor, a + b
        yield -factor, a
        yield -factor, b


def split_terms():
    yield -C, S
    yield -C, C
    for m in range(M):
        yield from stage_terms((P, Q), m, C * S)
    yield from stage_terms((fmpq_poly([1]), fmpq_poly()), M, P**2 * (1 + Q))
    yield from stage_terms((fmpq_poly(), fmpq_poly([1])), M, Q**2 * (1 + P))


def enclosure(poly, p):
    value = arb(0)
    for a in reversed(poly.coeffs()):
        value = value * p + arb(a)
    return value


def compute(endpoint):
    # arb(midpoint, radius) encloses the closed interval.
    bound = arb(endpoint.numerator) / endpoint.denominator
    p = arb(bound / 2, bound / 2)
    log_coefficient = fmpq_poly()
    residual = arb(0)
    residual_derivative = arb(0)
    for sign_factor, log_arg in split_terms():
        valuation = next(i for i, a in enumerate(log_arg.coeffs()) if a)
        log_coefficient += valuation * sign_factor * log_arg
        regular = fmpq_poly(log_arg.coeffs()[valuation:])
        weight = sign_factor * log_arg
        regular_value = enclosure(regular, p)
        assert regular_value > 0
        residual += enclosure(weight, p) * regular_value.log()
        residual_derivative += (
            enclosure(weight.derivative(), p) * regular_value.log()
            + enclosure(weight, p) * enclosure(regular.derivative(), p) / regular_value
        )
    assert log_coefficient[0] == 0
    assert log_coefficient[1] / DEN[0] == -1
    d = enclosure(DEN, p)
    dd = enclosure(DEN.derivative(), p)
    a = enclosure(log_coefficient, p)
    a_divided = enclosure(fmpq_poly(log_coefficient.coeffs()[1:]), p)
    a_derivative = enclosure(log_coefficient.derivative(), p) / d - a * dd / d**2
    regular_slope = a_divided / d + residual_derivative / d - residual * dd / d**2
    # eps_1/(p q) <= 24 c (9s^2+2cs)/(s+2) for M=3.
    # Use the more conservative bound 12(9p^2+2p).
    tail_slope = 12 * (9 * bound**2 + 2 * bound)
    result = {
        "cutoff": str(endpoint),
        "M": M,
        "log_coefficient_at_zero": str(log_coefficient[0]),
        "log_coefficient_p_derivative_at_zero": str(log_coefficient[1] / DEN[0]),
        "log_coefficient_p_derivative_range": str(a_derivative),
        "regular_slope_range": str(regular_slope),
        "tail_slope_upper_range": str(tail_slope),
    }
    if a_derivative < -arb(1)/2:
        lower = -bound.log()/2 + regular_slope - tail_slope
        result["derivative_lower_range"] = str(lower)
        result["certified_rational_lower"] = "9/10" if lower > arb(9)/10 else None
        result["strict"] = bool(lower > 0)
    else:
        result["strict"] = False
    return result


if __name__ == "__main__":
    result = compute(Fraction(1, 128))
    assert result["strict"] and result["certified_rational_lower"] == "9/10", result
    Path(__file__).with_name("FIB_ENTROPY_ENDPOINT_READBACK.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    print("FIB ENTROPY ENDPOINT CERTIFIED", result)
