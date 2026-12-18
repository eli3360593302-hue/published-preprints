"""Outward-rounded rectangle certificate for the n=4 base measure."""
from dataclasses import dataclass

SCALE = 10**24


@dataclass(frozen=True)
class I:
    lo: int
    hi: int

    def __add__(self, other):
        return I(self.lo + other.lo, self.hi + other.hi)

    def __sub__(self, other):
        return I(self.lo - other.hi, self.hi - other.lo)

    def __mul__(self, other):
        products = (self.lo * other.lo, self.lo * other.hi,
                    self.hi * other.lo, self.hi * other.hi)
        return I(min(products) // SCALE, -((-max(products)) // SCALE))

    def __truediv__(self, other):
        assert other.lo > 0
        return self * I(SCALE**2 // other.hi, -((-SCALE**2) // other.lo))


def exact(number):
    return I(number * SCALE, number * SCALE)


def hull(*intervals):
    return I(min(a.lo for a in intervals), max(a.hi for a in intervals))


def d(u):
    return exact(1) - u + u * u


def e(u):
    return exact(1) - exact(2) * u + exact(2) * u * u


def hplus(u):
    return exact(4) + exact(2) / e(u) - exact(3) * (exact(2) - u) / d(u)


def certificate(cells=5000):
    assert SCALE % cells == 0 and cells % 10 == 0
    step = SCALE // cells
    dt = I(step, step)
    one = exact(1)
    half = I(SCALE // 2, SCALE // 2)
    cut = 3 * cells // 5
    exponent = one
    F3 = F4 = tail = exact(0)
    moments = [exact(0) for _ in range(4)]
    for index in range(cells):
        left = I(index * step, index * step)
        right = I((index + 1) * step, (index + 1) * step)
        span = hull(left, right)
        d_box = hull(d(left), d(right))
        e_box = hull(e(left), e(right))
        if left.hi <= half.lo <= right.lo:
            d_box = hull(d_box, d(half))
            e_box = hull(e_box, e(half))
        log_increment = ((span + one) / d_box + exact(4) * span / e_box) * dt
        assert 0 <= log_increment.lo <= log_increment.hi < SCALE
        # For x>=0, 1+x <= exp(x) <= 1/(1-x) when x<1.
        next_exponent = hull(exponent * (one + log_increment),
                             exponent / (one - log_increment))
        exp_box = hull(exponent, next_exponent)
        f3 = span * (one + span) * exp_box / (d_box * d_box * e_box)
        f4 = span * (one + exact(2) * span * span) * exp_box / (d_box * e_box * e_box)
        next3, next4 = F3 + f3 * dt, F4 + f4 * dt
        C3, C4 = hull(F3, next3), hull(F4, next4)
        reverse = one - span
        g = reverse * reverse * reverse / exp_box
        if index < cut:
            h_box = hull(hplus(left), hplus(right))
            for slot, integrand in enumerate((C3, C4, C3 * h_box, C4 * h_box)):
                moments[slot] = moments[slot] + integrand * g * dt
        else:
            tail = tail + C3 * g * dt
        if index + 1 == cut:
            assert 2 * next4.hi < 3 * next3.lo
            cut_ratio = next4 / next3
        F3, F4, exponent = next3, next4, next_exponent
    determinant = moments[0] * moments[3] - moments[1] * moments[2]
    assert determinant.lo > 8 * SCALE // 10**6
    assert tail.hi < 3 * SCALE // 1000
    assert determinant.lo > (tail * tail * half).hi
    print(f"cells={cells}, all bounds have denominator {SCALE}")
    print(f"determinant: [{determinant.lo}, {determinant.hi}]")
    print(f"tail mass: [{tail.lo}, {tail.hi}]")
    print(f"cut ratio: [{cut_ratio.lo}, {cut_ratio.hi}]")


if __name__ == "__main__":
    certificate()

