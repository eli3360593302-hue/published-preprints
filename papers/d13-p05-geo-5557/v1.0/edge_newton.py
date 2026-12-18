"""Exact Newton-basis certificates for the edges of the coherent path coefficient array."""

import argparse
import hashlib
import json


def coefficient(vector, index):
    return vector[index] if 0 <= index < len(vector) else 0


def apply(matrix, vector, size):
    return tuple(
        [
            sum(
                factor * coefficient(source, k - shift)
                for polynomial, source in zip(row, vector)
                for shift, factor in enumerate(polynomial)
            )
            for k in range(size)
        ]
        for row in matrix
    )


def samples(steps, matrix, seed, output, size):
    vector = seed
    for _ in range(steps):
        yield apply((output,), vector, size)[0]
        vector = apply(matrix, vector, size)


def newton(values):
    column = list(values)
    while column:
        yield column[0]
        column = [b - a for a, b in zip(column, column[1:])]


def verify(limit):
    size = limit + 2
    left = (
        (((1, 2), (0, 1)), ((0, 1, 1), (1, 1))),
        ((2,), (0, 1)), ((2, 1), (2,)),
    )
    # S(z) = z^3 M(1/z)^2, with M in the original, unshifted state coordinates.
    reverse = (
        ((1, 5, 4, 1), (3, 2, 0, 0)),
        ((0, 3, 5, 2), (1, 2, 2, 1)),
    )
    right_even = (reverse, ((2,), (1,)), ((1, 2), (2,)))
    right_odd = (reverse, ((1, 4, 2), (0, 3, 3)), ((1, 2), (2,)))
    cases = (
        ("left", left, lambda k: 2 * k, lambda m: m + (m + 1) // 2 + 1),
        ("right_even", right_even, lambda k: 4 * k + 2, lambda h: 3 * h + 1),
        ("right_odd", right_odd, lambda k: 4 * k + 2, lambda h: 3 * h + 3),
    )
    result = {}
    for name, problem, degree, support in cases:
        values = list(samples(degree(limit) + 2, *problem, size))
        digest = hashlib.sha256()
        count = 0
        for k in range(1, limit + 1):
            cap = degree(k)
            defects = [a[k] ** 2 - a[k - 1] * a[k + 1] for a in values[: cap + 2]]
            base = list(newton(defects))
            assert base[-1] == 0, (name, k, cap, base[-1])
            assert min(base) >= 0, (name, k, base)
            first = next(j for j in range(len(base)) if support(j) >= k)
            assert base[first] > 0, (name, k, first, base)
            count += len(base) - 1
            digest.update((",".join(map(str, base[:-1])) + "\n").encode("ascii"))
        result[name] = {"checked_newton_coefficients": count, "sha256": digest.hexdigest()}
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, default=128)
    arguments = parser.parse_args()
    if arguments.width < 1:
        parser.error("--width must be positive")
    print(json.dumps({"width": arguments.width, "checks": verify(arguments.width)}, indent=2))
