"""Extend the exact Newton certificate from width 128 to 172."""

import hashlib
import json
import sys
from pathlib import Path


def coefficients(matrix, vector, size):
    result = [[0] * size for _ in matrix]
    for row, target in zip(matrix, result):
        for polynomial, source in zip(row, vector):
            for shift, factor in enumerate(polynomial):
                if factor:
                    for k in range(min(len(source), size - shift)):
                        target[k + shift] += factor * source[k]
    return result


def sample(matrix, seed, output, size, count):
    vector = seed
    for _ in range(count):
        yield coefficients((output,), vector, size)[0]
        vector = coefficients(matrix, vector, size)


def newton(values):
    while values:
        yield values[0]
        values = [right - left for left, right in zip(values, values[1:])]


def verify(first=129, last=172):
    positive = (((1, 2), (0, 1)), ((0, 1, 1), (1, 1)))
    reverse = (((1, 5, 4, 1), (3, 2)), ((0, 3, 5, 2), (1, 2, 2, 1)))
    cases = (
        ("left", positive, ((2,), (0, 1)), ((2, 1), (2,)),
         lambda k: 2*k, lambda m: m + (m+1)//2 + 1),
        ("right_even", reverse, ((2,), (1,)), ((1, 2), (2,)),
         lambda k: 4*k+2, lambda m: 3*m+1),
        ("right_odd", reverse, ((1, 4, 2), (0, 3, 3)), ((1, 2), (2,)),
         lambda k: 4*k+2, lambda m: 3*m+3),
    )
    result = {}
    for name, matrix, seed, output, degree, support in cases:
        samples = list(sample(matrix, seed, output, last + 2, degree(last) + 2))
        digest = hashlib.sha256()
        count = 0
        for k in range(first, last + 1):
            cap = degree(k)
            values = [a[k]**2 - a[k-1]*a[k+1] for a in samples[:cap + 2]]
            diffs = list(newton(values))
            assert diffs[-1] == 0 and min(diffs) == 0, (name, k)
            first_supported = next(j for j in range(len(diffs)) if support(j) >= k)
            assert diffs[first_supported] > 0, (name, k, first_supported)
            count += cap + 1
            digest.update((",".join(map(str, diffs[:-1])) + "\n").encode("ascii"))
        result[name] = {"checked_newton_coefficients": count, "sha256": digest.hexdigest()}
    return {"first": first, "last": last, "checks": result}


if __name__ == "__main__":
    receipt = json.dumps(verify(), indent=2) + "\n"
    if len(sys.argv) == 2:
        Path(sys.argv[1]).write_text(receipt, encoding="ascii")
    print(receipt, end="")
    print("NEWTON EXTENSION PASS")
