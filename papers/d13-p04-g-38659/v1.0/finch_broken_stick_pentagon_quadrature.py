"""Deterministic floating-point check of the exact angular mean formula."""

from math import factorial, pi

import numpy as np
from numpy.polynomial.legendre import leggauss


def angle_integral(sides, order):
    """Return total probability, conditional mean and circumcenter-outside mass."""
    point, weight = leggauss(order)
    point = (1 + point) / 2
    weight = weight / 2
    axis = (point,) * (sides - 2)
    ratios = np.meshgrid(*axis, indexing="ij", sparse=True)
    weights = np.meshgrid(*((weight,) * (sides - 2)), indexing="ij", sparse=True)
    weights_product = 1
    for local_weights in weights:
        weights_product = weights_product * local_weights
    ratios = [*ratios, 1]
    width = sum(ratios)
    total_weight = moment_weight = outside_weight = 0.0
    for radial, radial_weight in zip(point, weight):
        scale = pi / (1 + radial * width)
        angle = scale * radial
        angles = [*(angle * ratio for ratio in ratios), scale]
        sines = [np.sin(alpha) for alpha in angles]
        cosines = [np.cos(alpha) for alpha in angles]
        total_sine = sum(sines)
        numerator = 0
        for i, sine in enumerate(sines):
            product = sine
            for j, cosine in enumerate(cosines):
                if i != j:
                    product = product * cosine
            numerator = numerator + product

        angular_weight = (
            radial_weight * weights_product * radial ** (sides - 2)
            * scale ** sides / pi
            * numerator / total_sine ** sides
        )
        signed_area = sum(s * c for s, c in zip(sines, cosines)) / (4 * total_sine ** 2)
        total_weight += float(np.sum(angular_weight))
        moment_weight += float(np.sum(angular_weight * signed_area))
        outside_weight += float(np.sum(angular_weight * (scale > pi / 2)))

    multiplier = sides * (sides - 1) * factorial(sides - 1)
    probability = multiplier * total_weight
    expected_probability = 1 - sides / 2 ** (sides - 1)
    return probability, multiplier * moment_weight / expected_probability, (
        multiplier * outside_weight / expected_probability
    )


if __name__ == "__main__":
    checks = [
        (3, 24, pi / 105),
        (4, 24, 17 * pi / 525 - pi * pi / 160),
        (5, 12, None),
        (5, 24, None),
        (5, 40, None),
    ]
    for sides, order, expected_area in checks:
        volume, area, outside = angle_integral(sides, order)
        assert abs(volume - (1 - sides / 2 ** (sides - 1))) < 1e-8
        if expected_area is not None:
            assert abs(expected_area - area) < 1e-10
        print(f"sides={sides} nquad={order} P={volume:.15g} "
              f"mean={area:.15g} outside_mass_diagnostic={outside:.9g}")
