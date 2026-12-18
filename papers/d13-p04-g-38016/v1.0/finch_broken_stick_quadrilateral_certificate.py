from flint import acb, arb, ctx

ctx.prec = 184
TOLERANCE = arb(2) ** -135
PI = arb.pi()
HALF = arb(1) / 2
NAN = acb("nan")


def bounded_integral(function):
    return acb.integral(
        function, 0, 1, rel_tol=TOLERANCE, abs_tol=TOLERANCE
    ).real


def carlson_amplitude(sine, m):
    # Integral of (1-m sin(theta)^2)^(-1/2) cos(theta)^2
    # from 0 to arcsin(sine), expressed without needing the arcsine.
    s2 = sine * sine
    x = 1 - s2
    y = 1 - m * s2
    # For the complete case x=0 identically. RF/RD are holomorphic
    # in the varying arguments when they have positive real part.
    if not ((x.is_zero() or x.real > 0) and y.real > 0):
        return NAN
    return sine * (
        acb.elliptic_rf(x, y, 1) - (s2 / 3) * acb.elliptic_rd(x, y, 1)
    )


def survival(s):
    r = s * s
    a0 = (1 - (1 - 4 * s).sqrt()) / 2
    width = HALF - a0

    def base(t, analytic):
        a = a0 + width * t
        b = 1 - a
        m = 1 - r / (a * b) ** 2
        return width * a * b * m * carlson_amplitude(acb(1), m)

    full = bounded_integral(base)
    if r >= arb(1) / 27:
        return 24 * full

    phase = (1 - 54 * r).acos() / 3
    lower = (1 + 2 * (phase - 2 * PI / 3).cos()) / 6
    upper = (1 + 2 * phase.cos()) / 6
    negative = (1 + 2 * (phase + 2 * PI / 3).cos()) / 6
    span = upper - lower

    def cap(t, analytic):
        sine, cosine = (PI * t / 2).sin(), (PI * t / 2).cos()
        a = lower + span * sine**2
        b = 1 - a
        m = 1 - r / (a * b) ** 2
        beta = span * sine * cosine * (2 * (a - negative) / (1 - 2 * a)).sqrt(analytic=analytic)
        arg = beta / (a * m.sqrt(analytic=analytic))
        return PI * span * sine * cosine * (
            a * b * m * carlson_amplitude(arg, m) - a * beta
        )

    return 24 * (full - bounded_integral(cap))


if __name__ == "__main__":
    lower = arb("0.16961730635843462407068725167933")
    upper = arb("0.16961730635843462407068725167935")
    below = survival(lower) - HALF
    above = survival(upper) - HALF
    print("S(lower)-1/2:", below, flush=True)
    print("S(upper)-1/2:", above, flush=True)
    assert below > 0 and above < 0
