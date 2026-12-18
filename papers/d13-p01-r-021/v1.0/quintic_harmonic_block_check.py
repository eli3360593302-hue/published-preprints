"""Exact checker for the quintic-block identities in OEIS A227014."""

from fractions import Fraction
from math import comb


TAIL_START = 40
SOURCE_NUMERATOR_DESCENDING = (
    1, -4, 5, 9, 54, 117, 117, 122, 118, 122, 118, 122, 118, 122,
    118, 122, 118, 122, 118, 122, 118, 122, 118, 122, 118, 122, 118, 122,
    118, 122, 118, 122, 118, 122, 118, 122, 118, 122, 118, 122, 118, 122,
    118, 122, 118, 122, 118, 122, 118, 122, 118, 122, 118, 122, 118, 122,
    118, 122, 118, 122, 118, 122, 118, 122, 118, 122, 119, 117, 129, 107,
    134, 106, 134, 106, 134, 106, 134, 106, 134, 106, 134, 106, 134, 107,
    129, 117, 119, 122, 118, 122, 118, 122, 118, 122, 118, 122, 118, 122,
    118, 122, 118, 122, 118, 122, 118, 122, 118, 122, 118, 122, 118, 122,
    118, 122, 118, 122, 118, 122, 118, 122, 118, 122, 118, 122, 118, 122,
    118, 122, 118, 122, 118, 122, 118, 122, 118, 122, 118, 122, 118, 122,
    118, 122, 118, 122, 117, 126, 113, 113, 64, 5, 1,
)


def add(a, b):
    result = [0] * max(len(a), len(b))
    for i, value in enumerate(a):
        result[i] += value
    for i, value in enumerate(b):
        result[i] += value
    return result


def scale(a, factor):
    return [value * factor for value in a]


def subtract(a, b):
    return add(a, scale(b, -1))


def multiply(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, left in enumerate(a):
        for j, right in enumerate(b):
            result[i + j] += left * right
    return result


def power(a, exponent):
    result = [1]
    for _ in range(exponent):
        result = multiply(result, a)
    return result


def polynomial_numerator(n):
    return (((((288*n - 720)*n + 840)*n - 540)*n + 170)*n + 125)


def tail_polynomial_certificates():
    polynomial_n = [TAIL_START, 1]
    a = power([TAIL_START - 1, 1], 5)
    b = power(polynomial_n, 5)
    length = subtract(b, a)
    center_twice = add(add(a, b), [1])
    radius_twice = subtract(length, [1])
    p = [0]
    for degree, coefficient in enumerate([125, 170, -540, 840, -720, 288]):
        p = add(p, scale(power(polynomial_n, degree), coefficient))

    length_square = power(length, 2)
    shifted_length = subtract(length_square, [1])
    center_square = power(center_twice, 2)
    radius_square = power(radius_twice, 2)
    j = subtract(center_square, radius_square)
    y = scale(
        multiply(
            shifted_length,
            add(subtract(scale(power(length_square, 2), 3),
                         scale(length_square, 18)), [31]),
        ), 5,
    )
    h = scale(power(center_twice, 6), 105)
    h = add(h, scale(multiply(shifted_length, power(center_twice, 4)), 35))
    moment4 = multiply(shifted_length, subtract(scale(length_square, 3), [7]))
    h = add(h, scale(multiply(moment4, center_square), 7))
    h = add(h, y)

    x = scale(power(center_twice, 7), 144 * 105)
    upper = subtract(multiply(add(p, [1]), h), x)
    lower_denominator = add(multiply(j, h), multiply(radius_square, y))
    lower = subtract(multiply(x, j), multiply(subtract(p, [1]), lower_denominator))
    for coefficients, degree in ((upper, 30), (lower, 40)):
        assert coefficients[0] > 0
        assert all(value > 0 for value in coefficients[:degree + 1])
        assert all(value == 0 for value in coefficients[degree + 1:])
    print("Tail n >= 40: 31 and 41 strictly positive coefficients.")


def log_ratio_bounds(b, a):
    z = Fraction(b - a, b + a)
    z_square = z*z
    power_z = z
    partial = Fraction()
    terms = 96
    for k in range(terms):
        partial += 2*power_z / (2*k + 1)
        power_z *= z_square
    return partial, partial + 2*power_z / ((2*terms + 1)*(1 - z_square))


def harmonic_correction(n):
    return Fraction(1, 2*n) - Fraction(1, 12*n*n) + Fraction(1, 120*n**4)


def floor_from_original(n):
    a, b = (n-1)**5, n**5
    length = b - a
    if n <= 2:
        total = sum((Fraction(1, j) for j in range(a + 1, b + 1)), Fraction())
        return length // total
    log_lower, log_upper = log_ratio_bounds(b, a)
    correction = harmonic_correction(b) - harmonic_correction(a)
    sum_lower = log_lower + correction - Fraction(1, 252*b**6)
    sum_upper = log_upper + correction + Fraction(1, 252*a**6)
    assert 0 < sum_lower <= sum_upper
    floor_lower = length // sum_upper
    floor_upper = length // sum_lower
    assert floor_lower == floor_upper, n
    return floor_lower


def generating_function_certificate():
    prefix = [floor_from_original(n) for n in range(1, TAIL_START)]
    exceptions = [(n, value, polynomial_numerator(n)//288)
                  for n, value in enumerate(prefix, start=1)
                  if value != polynomial_numerator(n)//288]
    print(f"Exact finite floors: {len(prefix)}. Deviations from polynomial floor: {exceptions}")
    denominator = multiply([(-1)**j * comb(5, j) for j in range(6)],
                           [1] + [0]*143 + [-1])
    last_exponent = TAIL_START - 2 + len(denominator) - 1
    series = prefix + [polynomial_numerator(n)//288
                       for n in range(TAIL_START, last_exponent + 2)]
    numerator = multiply(denominator, series)[:last_exponent + 1]
    expected = list(reversed(SOURCE_NUMERATOR_DESCENDING))
    expected += [0]*(len(numerator)-len(expected))
    assert numerator == expected
    print(f"Source numerator confirmed coefficientwise through exponent {last_exponent}.")


if __name__ == "__main__":
    tail_polynomial_certificates()
    generating_function_certificate()

