"""Exact certificate for the threshold-graph pineapple theorem.

Run with Python 3 and SymPy. No floating arithmetic or graph enumeration.
"""
from fractions import Fraction
from math import isqrt
from sympy import Poly, Rational, symbols


def cleared_gap(a, y, t, at_minimum_volume, quantitative):
    m = a + 1 + y
    z = y * (m + a) / 2
    k = a + z
    b = k + 1
    initial_volume = a * (a - 1)
    volume = m * (m - 1)
    if at_minimum_volume:
        total = volume + 2 * t * b + t * (t - 1)
    else:
        total = 2 * volume

    ta = t + a + 1
    tb = t + b
    tm = t + m
    gap = total * (
        volume * (t + 1) * ta * (b - m) - t * initial_volume * z * tm
    )
    gap -= volume * (m - 1) * (t + 1) * tb * ta * tm
    gap += (
        t * tb * ((a + 1) * initial_volume + k)
        + (initial_volume + (t + 2) * k) ** 2
    ) * ta * tm
    if quantitative:
        gap -= Rational(1, 8) * (m - 1) * (b - m) * total * t * (t + 1) * ta * tm
    return gap


def symbolic_checks():
    u, y, v = symbols("u y v")
    minimum = Poly(cleared_gap(u + 1, y, v + 1, True, False), u, y, v)
    assert all(coefficient > 0 for coefficient in minimum.coeffs())
    assert minimum.eval(y, 0).is_zero
    assert minimum.coeff_monomial(y) == 9

    sizes = []
    for a, offset_y in ((u + 4, y), (u + 1, y + 3)):
        poly = Poly(cleared_gap(a, offset_y, 1, False, True), u, y)
        assert all(coefficient > 0 for coefficient in poly.coeffs())
        sizes.append(len(poly.terms()))
    return len(minimum.terms()), sizes


def transition_polynomial(j, order_parameter):
    a = order_parameter
    return (
        a * (a - j * (j + 2)) * (j + 1) * (j + 2)
        - 2 * (a + j * (j - 1)) * (a + j * (j + 1))
    )


def finite_checks():
    scale = 10**7
    cases = low_checks = 0
    for j in range(2, 10):
        pivot = j * (j + 2) // 2 * 2
        while transition_polynomial(j, pivot) < 0:
            pivot += 2

        lower_volume = j * (j - 1)
        upper_volume = j * (j + 1)
        lower_phi = Fraction(lower_volume, j + 1)
        upper_phi = Fraction(upper_volume, j + 2)
        lower_psi = lower_volume * Fraction(2 * j + 1, 2)
        upper_psi = upper_volume * Fraction(2 * j + 3, 2)

        for volume in range(lower_volume + 2, upper_volume, 2):
            for b in range(j + 1, volume // 2 + 2):
                k = b - 1
                previous_volume = volume - 2 * k
                # a_lower <= (1+sqrt(1+4*previous_volume))/2, exactly.
                radical = isqrt((1 + 4 * previous_volume) * scale**2)
                a_lower = Fraction(scale + radical, 2 * scale)
                phi_bound = Fraction(volume, b + 1) + (
                    previous_volume * (b - a_lower - 1)
                    / (2 * (a_lower + 2) * (b + 1))
                )
                u_bound = ((a_lower + 1) * previous_volume + k) / 2 + Fraction(
                    (previous_volume + 3 * k) ** 2, 2 * (b + 1)
                )
                psi_bound = Fraction(3 * volume, 2) + u_bound
                first_a = max(2 * b, volume)

                for a in range(first_a, pivot, 2):
                    assert (
                        lower_phi - phi_bound + psi_bound / (a + volume)
                        - lower_psi / (a + lower_volume)
                    ) > 0, (j, volume, b, a)
                    low_checks += 1

                a = max(first_a, pivot)
                slope = upper_phi - phi_bound
                offset = (
                    slope * (a + volume) * (a + upper_volume)
                    + psi_bound * (a + upper_volume)
                    - upper_psi * (a + volume)
                )
                linear = slope * (2 * a + volume + upper_volume) + psi_bound - upper_psi
                assert min(slope, offset, linear) > 0, (j, volume, b)
                cases += 1
    return cases, low_checks


if __name__ == "__main__":
    continuous, rounding = symbolic_checks()
    cases, low_checks = finite_checks()
    print(f"minimum-volume gap coefficient count: {continuous}")
    print(f"two quantitative rounding coefficient counts: {rounding}")
    print(f"small-core triples: {cases}, exact finite-order comparisons: {low_checks}")

