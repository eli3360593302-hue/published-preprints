"""Check the supplied quartic certificate and the size-seven witness using exact arithmetic."""

from collections import defaultdict
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
import json
from pathlib import Path


def multiply(left, right):
    size = len(left)
    return [
        [sum(left[i][k] * right[k][j] for k in range(size)) for j in range(size)]
        for i in range(size)
    ]


def transpose(matrix):
    return [list(row) for row in zip(*matrix, strict=True)]


def frobenius_squared(matrix):
    return sum(entry * entry for row in matrix for entry in row)


def check_witness():
    n = 7
    signed_size = 20
    first_band = [3, 4, 3, 3, 4, 3]
    third_band = [-2, -3, -3, -2]
    fifth_band = [2, 2]
    bands = {1: first_band, 3: third_band, 5: fifth_band}
    u = [[0] * n for _ in range(n)]
    for step, band in bands.items():
        for i, entry in enumerate(band):
            u[i][i + step] = entry
    ut = transpose(u)
    left = multiply(ut, u)
    middle = multiply(u, u)
    right = multiply(u, ut)
    # We use the integer matrix (4*signed_size)*A.
    divisor = 4 * signed_size
    signed_diagonal = [-signed_size if i % 2 == 0 else signed_size for i in range(n)]
    upper = [[0] * n for _ in range(n)]
    for i in range(n):
        upper[i][i] = divisor * signed_diagonal[i]
        for j in range(i + 1, n):
            if (j - i) % 2 == 1:
                upper[i][j] = divisor * u[i][j]
            else:
                c = left[i][j] + 3 * middle[i][j] + right[i][j]
                upper[i][j] = c if signed_diagonal[i] < 0 else -c
    full = [
        [upper[min(i, j)][max(i, j)] for j in range(n)]
        for i in range(n)
    ]
    a4 = frobenius_squared(multiply(full, full))
    t4 = frobenius_squared(multiply(transpose(upper), upper))
    return upper, a4, t4


def check_positive(matrix):
    """Exact LDL elimination for an integer symmetric matrix."""
    schur = [[Fraction(x) for x in row] for row in matrix]
    pivots = []
    for k in range(len(schur)):
        pivot = schur[k][k]
        assert pivot > 0, (k, pivot)
        pivots.append(pivot)
        for i in range(k + 1, len(schur)):
            for j in range(k + 1, len(schur)):
                schur[i][j] -= schur[i][k] * schur[k][j] / pivot
    return pivots


def check_identity(certificate):
    n = certificate["n"]
    assert n == 6
    edges = list(combinations(range(n), 2))
    number_edges = len(edges)
    lookup = {edge: k for k, edge in enumerate(edges)}
    diagonal = [2 * number_edges + k for k in range(n)]
    assert type(certificate["denominator"]) is int
    denominator = certificate["denominator"]
    assert denominator > 0

    def conjugate(monomial):
        return tuple(sorted(
            (k + number_edges) % (2 * number_edges)
            if k < 2 * number_edges else k
            for k in monomial
        ))

    def add_product(left, right, coefficient):
        monomial = tuple(sorted(left + conjugate(right)))
        expansion[monomial] += coefficient

    def squared(linear_combination, factor):
        for left, a in linear_combination:
            for right, b in linear_combination:
                add_product(left, right, factor * a * b)

    # Symbol numbers 0..14 are the complex strict upper entries. The next
    # 15 numbers are their conjugates, and the last six are real diagonals.
    a = [[None] * n for _ in range(n)]
    for i in range(n):
        a[i][i] = diagonal[i]
    for i, j in edges:
        a[i][j] = lookup[i, j]
        a[j][i] = lookup[i, j] + number_edges

    expansion = defaultdict(int)
    # Form 4*denominator*(||A^2||_F^2 - ||T(A)^*T(A)||_F^2)
    # directly from each matrix product, independently of the derivation.
    for i in range(n):
        for j in range(n):
            a2 = [((a[i][k], a[k][j]), 1) for k in range(n)]
            truncated_gram = [((a[i][k], a[k][j]), 1) for k in range(min(i, j) + 1)]
            squared(a2, 4 * denominator)
            squared(truncated_gram, -4 * denominator)

    # Subtract the diagonal-completion squares.
    for i, j in edges:
        v = a[i][j]
        terms = [((diagonal[i], v), 2), ((diagonal[j], v), 2)]
        terms += [((a[i][k], a[k][j]), 3 if i < k < j else 1)
                  for k in range(n) if k not in (i, j)]
        squared(terms, -2 * denominator)

    block_sizes = defaultdict(int)
    smallest_pivot = None
    for block in certificate["blocks"]:
        monomials = [tuple(m) for m in block["monomials"]]
        size = len(monomials)
        assert size > 0 and len(set(monomials)) == size
        assert all(len(m) == 2 and all(type(k) is int and 0 <= k < 2 * number_edges
                                      for k in m) for m in monomials)
        block_sizes[size] += 1
        coefficients = block["upper"]
        assert len(coefficients) == size * (size + 1) // 2
        matrix = [[0] * size for _ in range(size)]
        for (i, j), coefficient in zip(
            combinations_with_replacement(range(size), 2), coefficients, strict=True
        ):
            assert type(coefficient) is int
            matrix[i][j] = matrix[j][i] = coefficient
        for pivot in check_positive(matrix):
            lowest = pivot / denominator
            smallest_pivot = lowest if smallest_pivot is None else min(smallest_pivot, lowest)
        for i in range(size):
            for j in range(size):
                add_product(monomials[i], monomials[j], -matrix[i][j])

    assert expansion and all(value == 0 for value in expansion.values())
    assert dict(block_sizes) == {4: 15, 15: 1}
    print("Exact coefficient equality for all", len(expansion), "encountered monomials.")
    print("Positive rational Gram blocks:", dict(block_sizes))
    print("Smallest LDL pivot exceeds 1/10000:", smallest_pivot > Fraction(1, 10000))


if __name__ == "__main__":
    data_path = Path(__file__).with_name("SCHATTEN4_N6_CERTIFICATE.json")
    data = json.loads(data_path.read_text(encoding="utf8"))
    check_identity(data)
    upper, a4, t4 = check_witness()
    assert t4 > a4, (a4, t4)
    print("Size-seven upper triangle:")
    for row in upper:
        print(row)
    print("Tr(A^4), Tr((T(A)^*T(A))^2), difference:", a4, t4, a4 - t4)


