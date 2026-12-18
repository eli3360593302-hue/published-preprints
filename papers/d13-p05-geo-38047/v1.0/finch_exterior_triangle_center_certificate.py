"""Outward ball replay of the two named exterior conformal centers."""

from flint import acb, arb, ctx


ctx.prec = 192

one = arb(1)
delta = arb(2) ** -32
tail = arb(2) ** -75
tol = arb(2) ** -95


def check_center(mu, base, reported):
    """The vertices are 0, base > 0, C in the upper half-plane."""
    a0, a1, a2 = mu
    cosine = (a2**2 - a0**2 - a1**2) / (2 * a0 * a1)
    # r_i are inverses of the prevertices.  Their order is counterclockwise.
    r1 = acb(cosine, (1 - cosine**2).sqrt())
    r = [acb(1), r1, -(a0 + a1 * r1) / a2]

    assert all(arb(1) / 3 < a < 1 for a in mu)
    for j in range(3):
        for k in range(j):
            assert abs(1 - r[k] / r[j]) > one / 2

    def radial_primitive(j):
        total = acb(0)
        for i in range(3):
            w = mu[j] + 1 - int(i == j)
            other = [(r[k] / r[j], mu[k] - int(i == k)) for k in range(3) if k != j]

            def integrand(s, analytic):
                s8 = s**8
                v = (s.log(analytic=analytic) * (8 * w - 1)).exp()
                for x, exponent in other:
                    v *= ((1 - x + x * s8).log(analytic=analytic) * exponent).exp()
                return 8 * v

            integral = acb.integral(integrand, delta, 1, rel_tol=tol, abs_tol=tol)
            # Appell integrand on the omitted part: two remaining powers
            # have magnitudes <=4 each since 1/4 <= |1-t*x| <= 2.
            # 16*delta**(8*w)/w < 48*2**(-256/3) < 2**(-75).
            integral += acb(arb(0, tail), arb(0, tail))
            total += mu[i] * r[i]**2 * integral
        return -total / r[j]

    ha, hb = radial_primitive(0), radial_primitive(1)
    scale = base / (hb - ha)
    center = -scale * ha
    radius = abs(scale)
    print(center, radius, flush=True)
    for value, decimal in zip((center.real, center.imag, radius), reported):
        assert abs(value - arb(decimal)) < arb("1e-20"), (value, decimal)


if __name__ == "__main__":
    check_center(
        [one / 2, 2 * one / 3, 5 * one / 6], one,
        ("0.323531399534023618408", "0.679823499675160884043", "0.654565803704221173843"),
    )
    check_center(
        [1 - (n * one / d).acos() / arb.pi() for n, d in [(-13, 27), (31, 39), (107, 117)]],
        6 * one,
        ("0.40169037411014140489", "3.13542798376920577215", "3.805336437458341266351"),
    )
