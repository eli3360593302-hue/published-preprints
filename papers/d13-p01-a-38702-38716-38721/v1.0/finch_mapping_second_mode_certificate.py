"""Fixed-point and integer certificates for Finch's random-mapping mode."""

from fractions import Fraction
from math import comb, factorial

SCALE = 10**40
ONE = (SCALE, SCALE)
ZERO = (0, 0)
CUT = 192
FINITE_END = 2047


def add(x, y):
    return x[0] + y[0], x[1] + y[1]


def subtract(x, y):
    return x[0] - y[1], x[1] - y[0]


def scale(x, p, q=1):
    assert p >= 0 and q > 0
    return x[0] * p // q, -((-x[1] * p) // q)


def multiply(x, y):
    products = [a * b for a in x for b in y]
    return min(products) // SCALE, -((-max(products)) // SCALE)


def exact_connected(n, fact):
    return sum(fact[n - 1] // fact[h] * n**h for h in range(n))


def integer_certificate():
    maximum = 199
    fact = [factorial(n) for n in range(maximum + 1)]
    connected = [0] + [exact_connected(n, fact) for n in range(1, maximum + 1)]
    # Ways to select a j-component containing vertex 1 and equip it with a map.
    rooted = [[0] + [comb(n - 1, j - 1) * connected[j] for j in range(1, n + 1)]
              if n else [0] for n in range(maximum + 1)]
    pointed = [[comb(n, j) * connected[j] for j in range(n + 1)]
               for n in range(maximum + 1)]

    def one_short(k):
        large = [1] + [0] * maximum
        for n in range(k, maximum + 1):
            large[n] = sum(rooted[n][j] * large[n - j] for j in range(k, n + 1))
        return [large[n] + sum(pointed[n][j] * large[n - j] for j in range(1, min(k, n + 1)))
                for n in range(maximum + 1)]

    previous = [1] + [n**n for n in range(1, maximum + 1)]
    for k in range(1, maximum + 1):
        current = one_short(k + 1)
        for n in range(max(k, 1), maximum + 1):
            assert connected[n] > previous[n] - current[n], (n, k)
        previous = current
    assert previous[1:] == connected[1:]
    print("Integer certificate: unique mode 0 for 1 <= n <= 199.")


def inverse_e():
    # Alternate partial sums ending at 61 (lower) and 60 (upper).
    upper = sum((Fraction((-1)**j, factorial(j)) for j in range(61)), Fraction())
    lower = upper - Fraction(1, factorial(61))
    return (lower.numerator * SCALE // lower.denominator,
            -((-upper.numerator * SCALE) // upper.denominator))


def component_coefficients(q):
    lam = [ZERO]
    power = ONE
    for j in range(1, 10):
        power = multiply(power, q)
        lam.append(scale(power, exact_connected(j, [factorial(i) for i in range(j)]),
                         factorial(j)))
    return lam


def one_short_polynomial(lam, k):
    exponential = [ONE]
    result = [ONE]
    for i in range(1, CUT + 1):
        total = ZERO
        cross_term = ZERO
        for j in range(1, min(k, i) + 1):
            product = multiply(lam[j], exponential[i - j])
            total = add(total, scale(product, j))
            cross_term = add(cross_term, product)
        exponential.append(subtract(ZERO, scale(total, 1, i)))
        result.append(add(exponential[i], cross_term))
    return result


def scaled_mapping_coefficients(q):
    result = [ONE, q]
    for n in range(2, FINITE_END + 1):
        result.append(scale(multiply(result[-1], q), n**(n - 1), (n - 1)**(n - 1)))
    return result


def connected_probability(n):
    term = scale(ONE, 1, n)
    result = term
    for j in range(n - 1, 0, -1):
        term = scale(term, j, n)
        result = add(result, term)
    return result


def certificate():
    integer_certificate()
    q = inverse_e()
    lam = component_coefficients(q)
    one_short = [one_short_polynomial(lam, k) for k in range(10)]
    masses = [[subtract(x, y) for x, y in zip(one_short[k - 1], one_short[k])]
              for k in range(1, 10)]

    # Upper bound on omitted absolute coefficient sum of each mass series.
    tail = scale(ONE, 2**36 * 2**(CUT + 1), 3**(CUT + 1))[1]
    assert tail * 10**20 < SCALE

    limits = [(sum(x[0] for x in coeff) - tail, sum(x[1] for x in coeff) + tail)
              for coeff in masses]
    assert 1000 * limits[1][0] > 59 * SCALE
    assert all(10000 * bound[1] < 535 * SCALE for k, bound in enumerate(limits, 1) if k != 2)
    print("Limit bounds: mass(2) > 0.059 and all other masses at 1..9 < 0.0535.")

    a = scaled_mapping_coefficients(q)
    for n in range(200, FINITE_END + 1):
        out = [multiply(a[n], connected_probability(n))]
        for coeff in masses:
            prod = [multiply(x, a[n - i]) for i, x in enumerate(coeff)]
            out.append((sum(x[0] for x in prod) - tail, sum(x[1] for x in prod) + tail))
        mode = 0 if n <= 433 else 2
        assert all(out[mode][0] > val[1] for k, val in enumerate(out) if k != mode), (n, out)
        assert 1000 * out[mode][0] > 58 * a[n][1], (n, out)
        if n in (433, 434):
            lo = (out[mode][0] - out[2 - mode][1]) * 10**9 // a[n][1]
            print(f"n={n}: gap between mode {mode} and {2 - mode} > {lo}e-9.")
    print("Fixed-point certificate: unique mode 0 for 200..433 and 2 for 434..2047,")
    print("among 0..9, with winning mass > 0.058 throughout.")


if __name__ == "__main__":
    certificate()
