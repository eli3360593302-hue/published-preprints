from fractions import Fraction as F

CUT = F(11, 1000)
STEP = F(1, 4)
ORDER = 48
PRECISION = 10**60


def rounded(x):
    return F(round(PRECISION * x), PRECISION)


def polynomial(radius, degree, value, slope):
    p = [value, slope] + [F(0)] * (ORDER - 1)
    for j in range(ORDER - 1):
        rj = radius * (j + 1) * (2 * j + 1) * p[j + 1]
        rj += (j * j + CUT * radius**2 - degree**2) * p[j]
        if j >= 1:
            rj += 2 * CUT * radius * p[j - 1]
        if j >= 2:
            rj += CUT * p[j - 2]
        p[j + 2] = -rj / (radius**2 * (j + 2) * (j + 1))
    return p


def uniform_residual(radius, degree, p):
    def c(j):
        return p[j] if 0 <= j <= ORDER else F(0)

    def residual(j):
        return (
            radius**2 * (j + 2) * (j + 1) * c(j + 2)
            + radius * (j + 1) * (2 * j + 1) * c(j + 1)
            + (j * j + CUT * radius**2 - degree**2) * c(j)
            + 2 * CUT * radius * c(j - 1)
            + CUT * c(j - 2)
        )

    assert all(residual(j) == 0 for j in range(ORDER - 1))
    tail = sum(abs(residual(j)) * STEP**j
               for j in range(ORDER - 1, ORDER + 3))
    return tail / radius**2


def solution_bounds(degree):
    value, slope, error = F(1), F(-4, 5), F(0)
    uniform_lower = value
    for k in range(56):
        radius = 1 + k * STEP
        p = polynomial(radius, degree, value, slope)
        local_error = 2 * (error + STEP * uniform_residual(radius, degree, p))
        terms = [p[j] * STEP**j for j in range(ORDER + 1)]
        lower = value - sum(map(abs, terms[1:])) - local_error
        uniform_lower = min(uniform_lower, lower)
        value = rounded(sum(terms))
        slope = rounded(sum(j * terms[j] / STEP for j in range(1, ORDER + 1)))
        error = local_error + F(1, PRECISION)
    return value, slope, error, uniform_lower


u0, d0, e0, _ = solution_bounds(0)
u1, d1, e1, lo1 = solution_bounds(1)
assert u0 + e0 < F(-9, 10)
assert d0 - e0 > F(1, 250)
assert lo1 > F(1, 2)
assert d1 - e1 > F(9, 1000)
assert max(e0, e1) < F(1, 10**8)
