"""Certified scalar and interval inequalities for the Kim–Park cut proof."""

from math import factorial

from flint import acb, arb, ctx


ctx.prec = 96


def q(numerator: int, denominator: int = 1) -> arb:
    return arb(numerator) / denominator


def exp_partial(value: arb, degree: int) -> arb:
    return sum((value**j / factorial(j) for j in range(degree + 1)), q(0))


def positive(value: arb, name: str) -> None:
    if not value > 0:
        raise AssertionError(f"{name}: failed to certify positivity of {value}")


OUTER_RADIUS = q(51, 200)
CORRECTION = q(6, 125)
FOREST_DERIVATIVE = q(7, 5) * OUTER_RADIUS / (1 - OUTER_RADIUS)
R_DERIVATIVE = (
    q(5, 4) * OUTER_RADIUS
    + q(11, 10) * OUTER_RADIUS**2 / (1 - OUTER_RADIUS)
)


def check_majorant_and_critical_point() -> None:
    r = OUTER_RADIUS
    positive(q(5, 66) - r**2, "quadratic majorant")
    positive(q(7, 5) - (1 + q(6, 5) * r**2) / (1 - q(17, 5) * r**2), "U' at R^2")
    positive(q(5, 4) - q(7, 5) / (1 + r**2)**2, "A' at R^2")
    positive(q(11, 10) - (1 + q(6, 5) * r**3) / (1 - q(17, 5) * r**3), "U' at R^3")
    positive(CORRECTION - q(6, 5) * (r**2 / 2 + r**3 / (3 * (1 - r))), "D and R")

    small = q(23, 100)
    small_correction = q(1, 24)
    positive(
        small_correction - q(6, 5) * (small**2 / 2 + small**3 / (3 * (1 - small))),
        "small radial correction",
    )
    positive(
        q(9, 5).log() - small * (q(4, 5) + small_correction).exp() - small_correction,
        "first crossing in y at small x",
    )
    positive(1 - small * q(9, 5) * (q(4, 5) + small_correction).exp(), "lower radius")

    large = q(49, 200)
    center = q(46, 25)
    lower_f2 = 1 + large**2
    lower_f3 = 1 + large**3
    lower_r = large**2 / 2 + large**3 / 3
    convex = large * (center**3 + 3 * lower_f2 * center + 2 * lower_f3) / 6
    convex += lower_r - center.log()
    slope = large * (center**2 + lower_f2) / 2 - 1 / center
    positive(convex - q(5, 2) * slope**2, "strongly convex lower function at upper radius")
    positive(large - q(1, 5), "curvature on y>=1")
    positive(small * q(19, 10) * (q(19, 10)**2 + 1) / 2 - 1, "upper critical y")
    positive(1 - large * q(7, 4) * (q(3, 4) + CORRECTION).exp(), "lower critical y")


def check_log_branch_and_real_side() -> None:
    r = OUTER_RADIUS
    d = CORRECTION
    max_modulus_y = q(17, 8)
    exponent = r * (max_modulus_y - 1 + d).exp() + d
    positive(max_modulus_y**2 - (4 + q(7, 10)**2), "outer y modulus")
    positive(1 - exponent, "exponent uses principal logarithm")
    positive(11 - (max_modulus_y - 1 + d).exp() - 3 * max_modulus_y, "contour bound")

    correction = d.expm1() + r * FOREST_DERIVATIVE * d.exp() + R_DERIVATIVE
    positive(q(3, 5) - correction, "linear x term dominates the real y side")
    positive(exp_partial(-q(1, 2), 3) - q(3, 5), "real y side at y<=1")
    positive(q(1, 10) - q(1).exp() + exp_partial(q(1), 3), "real y side at y>=1")

    positive(
        min(-((q(1, 2)**2 + q(3, 10)**2).sqrt()).log(), q(3, 5).atan())
        - r * d.exp() - d,
        "outer left side",
    )


def check_right_side(a: arb, b: arb, ratio: arb, nonnegative_x: bool) -> None:
    """Certified sign of Im((log y-R(x))/B(x,y))/Im(y) for real x."""
    base = (a - 1).exp()
    ymax = base * CORRECTION.exp()
    lower_error = q(0) if nonnegative_x else base * CORRECTION.expm1()
    max_tail = ymax * (
        ratio * (b.cosh() - 1 - b**2 / 2) + (b.sinh() / b - 1 - b**2 / 6)
    )
    positive(
        exp_partial(a - 1, 2) - lower_error - ratio * ymax - max_tail,
        "right side main sign",
    )
    positive(
        ratio * (a - lower_error) / 2 - ymax / 6,
        "right side quadratic term",
    )
    positive(ratio * (a.log() - CORRECTION) - 1 / a, "right side logarithmic slope")


def check_outer_right_and_lip_left() -> None:
    b = q(7, 10)
    abs_lower_b = (
        exp_partial(q(1), 3) - q(1).exp() * (b.cosh() - 1)
        - q(5, 4).exp() * CORRECTION.expm1()
    )
    positive(abs_lower_b - q(7, 4), "outer right B has positive real part")
    psi_x = (
        R_DERIVATIVE / q(7, 4)
        + (q(17, 8).log() + b / 2 + CORRECTION)
        * FOREST_DERIVATIVE * (q(9, 8) + CORRECTION).exp() / q(7, 4)**2
    )
    positive(1 - psi_x, "outer right contraction in x")
    check_right_side(q(2), b, q(4, 5), nonnegative_x=False)

    b = q(1, 2)
    upper_a = q(191, 100)
    upper_k = (upper_a - 1 + CORRECTION).exp()
    positive(
        exp_partial(upper_a - 1, 3) - upper_k * (b.cosh() - 1),
        "lip right B has positive real part",
    )
    check_right_side(upper_a, b, q(22, 25), nonnegative_x=True)

    lower_a = q(3, 2)
    lower_k = (lower_a - 1 + CORRECTION).exp()
    real_b_lower = exp_partial(lower_a - 1, 3) - lower_k * (b.cosh() - 1)
    positive(real_b_lower, "lip left B has positive real part")
    positive(q(13, 10) * real_b_lower - lower_k * b.sinh() / b, "lip left B phase")
    positive(lower_a.log() - CORRECTION, "lip left positive logarithmic real part")
    positive(
        1 / lower_a - b**2 / (3 * lower_a**3) - q(13, 20) * (lower_a**2 + b**2).log(),
        "lip left logarithmic phase",
    )


def check_horizontal(left: int, right: int, height: arb) -> None:
    """Cover [left/1000, right/1000] in steps of exactly 1/1000."""
    max_s = q(5, 4)
    tail = max_s**9 / factorial(9) / (1 - max_s / 10)
    # A single bound for all partial exponential orders 8 and above.
    positive(max_s**2 - (1 + height**2), "horizontal argument bound")
    smallest_gap = float("inf")
    for cell in range(left, right):
        real = arb(q(2 * cell + 1, 2000), q(1, 2000))
        log_modulus = abs(acb(real, height).log())
        s = acb(real - 1, height)
        partial = acb(1)
        term = acb(1)
        bounds = [abs(partial)]
        for k in range(1, 8):
            term *= s / k
            partial += term
            bounds.append(abs(partial))
        bounds.append((real - 1).exp() + tail)
        for bound in bounds:
            gap = log_modulus - OUTER_RADIUS * CORRECTION.exp() * bound - CORRECTION
            positive(gap, f"horizontal side [{cell}/1000,{cell + 1}/1000]")
            smallest_gap = min(smallest_gap, float(gap.lower()))
    print(f"horizontal [{left}/1000,{right}/1000], {right-left} boxes, "
          f"smallest certified gap > {smallest_gap:.6g} up to display rounding")


def check_density_and_tail() -> None:
    a_min, a_max, b_max = q(3, 2), q(191, 100), q(1, 2)
    lower_ratio = (1 / a_max - b_max**2 / (3 * a_max**3)) / OUTER_RADIUS
    positive(lower_ratio - 2 - q(1, 200), "lower conductance of the cut jump")
    positive(3 - 1 / (q(23, 100) * a_min) - q(1, 200), "upper cut jump ratio")
    positive(
        q(6, 5) - 1 / a_min**2
        - OUTER_RADIUS * ((a_max**2 + b_max**2).sqrt() - 1 + CORRECTION).exp(),
        "lip second derivative",
    )
    positive(q(5, 3) * q(23, 100) - q(3, 5)**2, "lip imaginary-part lower bound")
    positive(q(2, 49) - q(2, 512), "integration interval stays in the cut")
    positive(q(15, 2) - (2 + q(1, 256)).exp(), "integrand denominator")
    assert 11 * 61_440_000 * 49**512 < 51**512
    assert 49**2 * 513**3 < 51**2 * 512**3


def main() -> None:
    check_majorant_and_critical_point()
    check_log_branch_and_real_side()
    check_outer_right_and_lip_left()
    check_horizontal(500, 2000, q(7, 10))
    check_horizontal(1500, 1910, q(1, 2))
    check_density_and_tail()
    print("All scalar and interval bounds certified.")


if __name__ == "__main__":
    main()
