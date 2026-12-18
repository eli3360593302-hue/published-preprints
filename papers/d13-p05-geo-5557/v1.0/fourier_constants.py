"""Exact rational bounds used in the all-dimension interior for coherent path counts."""

from math import comb, factorial, prod

import sympy as sp


Q = sp.Rational
u, v = sp.symbols("u v")
LOW = Q(223, 100)
CUT = Q(17, 6)


def polynomial_numerator(expression):
    return sp.Poly(sp.fraction(sp.cancel(expression))[0], u)


def positive_in_shift(polynomial, at):
    return min(sp.Poly(polynomial.as_expr().subs(u, at + v), v).all_coeffs()) > 0


def positive_in_interval(polynomial, lo, hi):
    transformed = sp.Poly(polynomial.as_expr().subs(u, lo + (hi - lo)*v), v)
    degree = transformed.degree()
    return all(
        sum(transformed.nth(j)*Q(comb(i, j), comb(degree, j)) for j in range(i + 1)) > 0
        for i in range(degree + 1)
    )


def check_algebra():
    def derivative(f):
        return sp.cancel((u*u - 5)/(2*u)*sp.diff(f, u))

    z = (u*u - 5)/4
    lam = (u + 1)*(u*u + 2*u - 7)/8
    mu = derivative(sp.log(lam))
    eta = derivative(mu)
    p0, p1, p2 = 1/lam, 3*z/(2*lam), z*u/(2*lam)
    w = 1 - 5/(u*u)
    kappa = p0*p1 + p1*p2*w/4 + p2*p2*w*(1 - w)/2
    for f in (kappa/eta - Q(2, 5), (kappa + p0*p2)/eta - Q(7, 10)):
        numerator = polynomial_numerator(f)
        denominator = sp.Poly(sp.fraction(sp.cancel(f))[1], u)
        assert positive_in_shift(denominator, LOW)
        assert all(positive_in_interval(numerator, a, b) for a, b in zip(
            (LOW, Q(5, 2), Q(3)), (Q(5, 2), Q(3), Q(4))))
        assert positive_in_shift(numerator, Q(4))
    minus = sp.cancel(p2*(1 - p2)/eta - Q(2, 5))
    assert all(positive_in_shift(sp.Poly(polynomial, u), LOW)
               for polynomial in sp.fraction(minus))
    left = sp.cancel(eta/mu - Q(3, 8))
    right = sp.cancel(eta/(Q(3, 2) - mu) - Q(3, 8))
    assert all(positive_in_interval(sp.Poly(polynomial, u), LOW, CUT)
               for polynomial in sp.fraction(left))
    assert all(positive_in_shift(sp.Poly(polynomial, u), CUT)
               for polynomial in sp.fraction(right))

    P = 8*lam
    N2 = sp.cancel(4*u**3*P**2*eta/(u*u - 5))
    fj = eta
    for j, factor, bound in ((3, Q(21, 20), Q(8, 3)), (4, Q(11, 10), Q(4))):
        fj = derivative(fj)
        numerator = sp.cancel(2**j*u**(2*j - 1)*P**j*fj/(u*u - 5))
        denominator = 2**(j - 2)*u**(2*j - 4)*P**(j - 2)*N2
        adjusted_num = sp.Poly(numerator.subs(u, LOW + v), v)
        adjusted_den = sp.Poly(denominator.subs(u, LOW + v), v)
        assert adjusted_num.degree() == adjusted_den.degree()
        assert min(adjusted_den.all_coeffs()) > 0
        assert all(abs(adjusted_num.nth(i)) <= factor*adjusted_den.nth(i)
                   for i in range(adjusted_num.degree() + 1))
        assert factor*Q(32, 31)**(adjusted_num.degree() + 2*j - 1)*Q(8, 7)**j < bound


def inv_exp_upper(x):
    return 1/sum(x**j/factorial(j) for j in range(49))


def tail_second(b, a):
    return inv_exp_upper(b*a*a)*(a/(2*b) + 1/(4*b*b*a))


def check_integrals():
    a, b = Q(11, 24), Q(13, 24)
    sqrt_pi_lo, sqrt_pi_hi = Q(177, 100), Q(1773, 1000)
    sqrt_a_lo, sqrt_b_hi = Q(676, 1000), Q(92, 125)
    assert sqrt_pi_lo**2 < Q(157, 50) and sqrt_pi_hi**2 > Q(22, 7)
    assert sqrt_a_lo**2 < a and sqrt_b_hi**2 > b

    def moment_upper(j):
        return sqrt_pi_hi*prod(range(1, 2*j, 2))/(2**j*a**j*sqrt_a_lo)

    base = Q(47, 96)*(sqrt_pi_lo/(2*b*sqrt_b_hi) - 2*tail_second(b, Q(4)))
    penalty = Q(8, 31)*(Q(4, 9)**2*moment_upper(4)
                           + Q(16, 9)*moment_upper(3) + 4*moment_upper(2))
    plus_tail = Q(8, 7)*tail_second(Q(77, 240), Q(4))
    paired_tail = 3*tail_second(Q(4, 25), Q(8))
    minus = Q(8, 21)*64**2*inv_exp_upper(Q(128, 5))
    far = Q(44, 7)*(4 + 36*64)*64**2*inv_exp_upper(Q(128, 5))
    assert base > Q(27, 25)
    assert penalty < 53
    assert plus_tail < Q(1, 20)
    assert paired_tail < Q(1, 300)
    assert minus < Q(1, 1000000)
    assert far < Q(1, 2000)
    margin = Q(27, 25) - Q(53, 64) - Q(1, 20) - Q(1, 300) - Q(1, 1000000) - Q(1, 2000)
    assert margin > Q(19, 100)
    return margin


if __name__ == "__main__":
    check_algebra()
    print(f"FOURIER EXACT PASS. Normalized lower margin {check_integrals()} > 19/100.")
