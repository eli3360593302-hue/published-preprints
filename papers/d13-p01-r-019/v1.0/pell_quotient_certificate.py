"""Exact checks for the Pell-indexed PQ_6 formula."""
from fractions import Fraction
from math import isqrt

import sympy as sp


def centered_sum(precision, inverse_center_square):
    """Truncate the centered reciprocal-cube expansion after term precision."""
    return sum(
        (Fraction(2 * j + 1, 2) * Fraction(int(b.p), int(b.q)))
        * inverse_center_square ** (j + 1)
        for j in range(precision + 1)
        for b in (sp.bernoulli(2 * j, sp.Rational(1, 2)),)
    )


def certify_uniform_floor_window():
    """Check 0 < complete_4-(10M/261-1) < 1/M for M >= M_7."""
    y, z = sp.symbols("y z")
    r_lower = centered_sum(5, 4 / (2 * y - 1))
    r_upper = centered_sum(6, 4 / (2 * y - 1))
    # If E=1/(M-1/sqrt(R)), the two desired bounds on E are
    # A-261/(10M) and A-261M/(10M^2+261), with A=6M^3+12M.
    m_e_lower = 6 * y**2 + 12 * y - sp.Rational(261, 10)
    m_e_upper = 6 * y**2 + 12 * y - 261 * y / (10 * y + 261)
    r_at_e_lower = 1 / (y * (1 - 1 / m_e_lower) ** 2)
    r_at_e_upper = 1 / (y * (1 - 1 / m_e_upper) ** 2)

    def certified_positive(expr):
        num, den = sp.fraction(sp.cancel(expr))
        for part in (num, den):
            shifted = sp.Poly(part.subs(y, z + 195025**2), z)
            assert all(c >= 0 for c in shifted.all_coeffs())
            assert shifted.TC() > 0
        return sp.Poly(num, y)

    lo = certified_positive(r_lower - r_at_e_upper)
    hi = certified_positive(r_at_e_lower - r_upper)
    print("uniform numerator (degree, leading coefficient):", (lo.degree(), lo.LC()), (hi.degree(), hi.LC()))


def pell_parameters(k):
    m, q = 1, 1
    for _ in range(k):
        m, q = 3 * m + 2 * q, 4 * m + 3 * q
    return m, (q - 1) // 2


def rational_window_for_small_k(n):
    endpoint = max(n, 60)
    prefix = sum(Fraction(1, j**3) for j in range(n + 1, endpoint + 1))
    inv_center_square = Fraction(4, (2 * endpoint + 1) ** 2)
    return (
        prefix + centered_sum(9, inv_center_square),
        prefix + centered_sum(10, inv_center_square),
    )


def floor_sqrt_reciprocal_scaled(r, scale):
    return isqrt(scale**2 * r.denominator // r.numerator)


def cf_prefix(x, depth):
    output = []
    for _ in range(depth):
        a = x.numerator // x.denominator
        output.append(a)
        x -= a
        if not x:
            break
        x = 1 / x
    return output


def exact_first_seven(n):
    scale = 2**190
    lo, hi = rational_window_for_small_k(n)
    x_lo = Fraction(floor_sqrt_reciprocal_scaled(hi, scale), scale)
    x_hi = Fraction(floor_sqrt_reciprocal_scaled(lo, scale) + 1, scale)
    left = cf_prefix(x_lo, 7)
    right = cf_prefix(x_hi, 7)
    assert len(left) == 7 and left == right
    return left


def predicted_pq6(m):
    r = 10 * m % 261
    assert 1 <= r <= 260
    a5 = 260 // r
    j = 261 - a5 * r
    return r // j


def certify_residue_cycle():
    m, m_next = 1, 5
    start = (m, m_next)
    values = []
    for _ in range(60):
        values.append(predicted_pq6(m))
        m, m_next = m_next, (6 * m_next - m) % 261
    assert (m, m_next) == start
    periods = [d for d in range(1, 61) if all(values[k] == values[(k+d)%60] for k in range(60))]
    print("PQ_6 (k=0,...,59):", values)
    print("PQ_6 exact eventual period:", periods[0])


if __name__ == "__main__":
    certify_uniform_floor_window()
    certify_residue_cycle()
    for k in range(1, 7):
        m, n = pell_parameters(k)
        digits = exact_first_seven(n)
        print("k, M, N, actual prefix, eventual PQ6:", k, m, n, digits, predicted_pq6(m))
