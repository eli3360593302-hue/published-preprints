"""Integer interval certificate for the fair signed Hecke bound."""
from fractions import Fraction
from functools import lru_cache

D = 10**12
MAX_DIGIT = 10
DEPTH = 4
CAP = 20
FIRST_UNIFORM = 24


def ceildiv(a, b):
    return -(-a // b)


def positive_fraction_bounds(x):
    return x.numerator * D // x.denominator, ceildiv(x.numerator * D, x.denominator)


def atan_bounds(n, digits):
    total = sum((Fraction((-1)**j, (2*j+1)*n**(2*j+1))
                 for j in range(digits)), Fraction())
    next_term = Fraction((-1)**digits, (2*digits+1)*n**(2*digits+1))
    return sorted((total, total + next_term))


def cosine_bounds(x):
    term = Fraction(1)
    total = term
    for j in range(1, 13):
        term *= -x*x / ((2*j-1)*(2*j))
        total += term
    return total - term*x*x/(25*26), total


five_lo, five_hi = atan_bounds(5, 14)
two39_lo, two39_hi = atan_bounds(239, 5)
PI_LO = 16*five_lo - 4*two39_hi
PI_HI = 16*five_hi - 4*two39_lo


def lambda_bounds(k):
    lo = 2*cosine_bounds(PI_HI/k)[0]
    hi = 2*cosine_bounds(PI_LO/k)[1]
    return positive_fraction_bounds(lo)[0], positive_fraction_bounds(hi)[1]


def rho_bounds(k):
    lo, hi = D//2, 55*D//100
    scale = D**(k-1)
    while hi - lo > 1:
        m = (lo + hi)//2
        if m**k + (D-2*m)*scale > 0:
            lo = m
        else:
            hi = m
    return lo, hi


def log_mantissa(y):
    assert D <= y <= 2*D
    num, den = y-D, y+D
    tlo, thi = (D*num)//den, ceildiv(D*num, den)
    t2lo, t2hi = tlo*tlo//D, ceildiv(thi*thi, D)
    ulo, uhi = tlo, thi
    lo, hi = 0, 0
    for j in range(12):
        lo += (2*ulo)//(2*j+1)
        hi += ceildiv(2*uhi, 2*j+1)
        ulo, uhi = (ulo*t2lo)//D, ceildiv(uhi*t2hi, D)
    # Remaining exact terms < 2(1/3)^25/(25(1-1/9)) < 1/D.
    return lo, hi + 1


LN2_LO, LN2_HI = log_mantissa(2*D)


@lru_cache(maxsize=100_000)
def log_upper(x):
    # Our supplied rational argument is a positive upper bound.
    assert x > 0
    shift = 0
    while x > 2*D:
        x = ceildiv(x, 2)
        shift += 1
    while x < D:
        x *= 2
        shift -= 1
    return log_mantissa(x)[1] + shift * (LN2_HI if shift >= 0 else LN2_LO)


def projected_ranges(lo, hi, lamlo, lamhi, maxdigit):
    # None means +infinity for the upper endpoint.
    lower = lamlo + (0 if hi is None else D*D//hi)
    upper = None if lo == 0 else lamhi + ceildiv(D*D, lo)
    yield lower, upper
    for _ in range(maxdigit):
        lower = max(0, lamlo - ceildiv(D*D, lower)) if lower else 0
        if upper is None:
            upper = lamhi
        else:
            assert upper > 0
            upper = max(0, lamhi - D*D//upper)
        yield lower, upper


def bound(k, uniform=False):
    lamlo, lamhi = lambda_bounds(k)
    rlo, rhi = rho_bounds(k)
    if uniform:
        # lambda_k increases and the smaller root rho_k decreases with k.
        lamhi, rlo = 2*D, D//2
    digits = min(MAX_DIGIT, k-2)
    wlo, whi = [D], [D]
    for _ in range((digits+1)*DEPTH):
        wlo.append(wlo[-1]*rlo//D)
        whi.append(ceildiv(whi[-1]*rhi, D))

    def visit(lo, hi, exponent, remaining):
        if remaining == 0:
            up = CAP*D if hi is None else min(CAP*D, ceildiv(hi*D, lamlo))
            u = log_upper(up)
            return ceildiv(u*(whi[exponent] if u >= 0 else wlo[exponent]), D)
        return sum(visit(l, h, exponent+j+1, remaining-1)
                   for j, (l,h) in enumerate(projected_ranges(lo, hi, lamlo, lamhi, digits)))

    kept = visit(0, None, 0, DEPTH)
    rho = Fraction(rhi, D)
    omitted = (DEPTH*rho**(digits+2)/(1-rho)
               if uniform or digits < k-2 else Fraction())
    missed = ceildiv(omitted.numerator*log_upper(CAP*D), omitted.denominator)
    far_tail = positive_fraction_bounds(2*Fraction(55,100)**CAP)[1]
    return kept + missed + far_tail


if __name__ == "__main__":
    result = [(str(k), bound(k)) for k in range(4, FIRST_UNIFORM)]
    result += [(f"{FIRST_UNIFORM}+", bound(FIRST_UNIFORM, uniform=True))]
    for k, n in result:
        print(k, n, "/", D)
    assert all(n < -D//100 for _, n in result)
