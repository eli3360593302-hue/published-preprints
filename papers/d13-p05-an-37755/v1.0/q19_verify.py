"""Verify both ideal identities and the known cyclic orbit using only integers."""

import json
from collections import defaultdict
from pathlib import Path

PRIME = 19
ZERO = (0, 0, 0, 0)
UNIVARIATE_ONE = (1, 0, 0, 0, 0)
MU = (10, 15, 3, 5, 0, 1)


def normalize(value):
    return {e: c % PRIME for e, c in value.items() if c % PRIME}


def multiply(first, second):
    result = defaultdict(int)
    for a, c in first.items():
        for b, d in second.items():
            result[tuple(i + j for i, j in zip(a, b))] += c * d
    return normalize(result)


def difference(first, second):
    result = defaultdict(int, first)
    for exponent, coefficient in second.items():
        result[exponent] -= coefficient
    return normalize(result)


def seed_identities():
    filename = Path(__file__).with_name("q19_seed_certificates.json")
    cert = json.loads(filename.read_text(encoding="utf-8"))
    assert cert["prime"] == PRIME and cert["cutoff"] == 12
    one = {ZERO: 1}
    xs = [tuple(int(i == j) for i in range(4)) for j in range(4)]
    coordinates = [{e: -1 for e in xs}, *({e: 1} for e in xs)]
    equations = []
    for i in range(5):
        nested = one
        for shift in range(1, 5):
            difference_from_origin = difference(coordinates[(i + shift) % 5], coordinates[i])
            nested = difference(one, multiply(difference_from_origin, nested))
        equations.append(nested)
    targets = [
        {(2, 0, 0, 0): 1, ZERO: 9, **dict(zip(xs, (2, 2, 6, -8)))},
        {(1, 1, 0, 0): 1, ZERO: 8, **dict(zip(xs, (5, -8, 4, 5)))},
    ]
    assert len(cert["terms"]) == len(targets)
    for certificate, target in zip(cert["terms"], targets):
        multipliers = [defaultdict(int) for _ in equations]
        for equation, e1, e2, e3, e4, weight in certificate:
            exponent = (e1, e2, e3, e4)
            assert 0 <= equation < 5 and min(exponent) >= 0 and sum(exponent) <= 8
            multipliers[equation][exponent] += weight
        accumulator = defaultdict(int)
        for equation, multiplier in zip(equations, multipliers):
            for exponent, coefficient in multiply(equation, multiplier).items():
                accumulator[exponent] += coefficient
        assert normalize(accumulator) == normalize(target)


def add(left, right, right_weight=1):
    return tuple((a + right_weight * b) % PRIME for a, b in zip(left, right))


def field_product(left, right):
    terms = [0] * 9
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            terms[i + j] += a * b
    for i in range(8, 4, -1):
        lead = terms[i] % PRIME
        for j, c in enumerate(MU[:5]):
            terms[i - 5 + j] -= lead * c
    return tuple(c % PRIME for c in terms[:5])


def field_power(base, exponent):
    result = UNIVARIATE_ONE
    while exponent:
        if exponent & 1:
            result = field_product(result, base)
        exponent >>= 1
        if exponent:
            base = field_product(base, base)
    return result


def known_orbit():
    eta = (0, 1, 0, 0, 0)
    zero = (0, 0, 0, 0, 0)
    assert field_power(eta, 19**5) == eta
    assert all(sum(c * i**j for j, c in enumerate(MU)) % 19 != 0 for i in range(19))
    q = 19**3
    eta_conjugates = [field_power(eta, q**i) for i in range(5)]
    theta = zero
    for i, eta_i in enumerate(eta_conjugates):
        theta = add(theta, eta_i, i * pow(5, -1, PRIME))
    assert add(field_power(theta, q), theta, -1) == eta
    theta_conjugates = [field_power(theta, q**i) for i in range(5)]
    assert len(set(theta_conjugates)) == 5
    assert all(sum(row[j] for row in theta_conjugates) % PRIME == 0 for j in range(5))
    for i, point in enumerate(theta_conjugates):
        nested = UNIVARIATE_ONE
        for k in range(1, 5):
            delta = add(theta_conjugates[(i+k) % 5], point, -1)
            nested = add(UNIVARIATE_ONE, field_product(delta, nested), -1)
        assert nested == zero
    print("theta =", theta, "in coefficient order 1,eta,...,eta^4")
    print("q-Frobenius rotation:", theta_conjugates)


if __name__ == "__main__":
    seed_identities()
    known_orbit()
    print("TWO MOD19 IDEAL IDENTITIES AND FIVE CENTERED POINTS VERIFIED")

