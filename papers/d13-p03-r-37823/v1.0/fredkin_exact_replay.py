"""Exact two-spin block Hokkyo test for the four original Fredkin Pauli deletions."""
from itertools import product
from sys import argv
from json import dumps
from time import process_time, perf_counter

import sympy as sp

IDENTITY = "II"
PAULIS = tuple(
    a + b for a, b in product("IXYZ", repeat=2) if a + b != IDENTITY
)
SINGLE_PRODUCT = {
    ("X", "Y"): ("Z", 1), ("Y", "Z"): ("X", 1), ("Z", "X"): ("Y", 1),
    ("Y", "X"): ("Z", -1), ("Z", "Y"): ("X", -1), ("X", "Z"): ("Y", -1),
}
TRIPLE_TERMS = (
    ("A", "XXZ", 1), ("B", "YYZ", 1), ("C", "ZXX", -1), ("D", "ZYY", -1),
)
LAMBDA = sp.Symbol("u")


def mul_single(left, right):
    if left == "I":
        return right, 0
    if right == "I":
        return left, 0
    if left == right:
        return "I", 0
    return SINGLE_PRODUCT[left, right]


def mul_string(left, right):
    product_terms = [mul_single(a, b) for a, b in zip(left, right)]
    return "".join(term[0] for term in product_terms), sum(
        term[1] for term in product_terms
    ) % 4


def plus(*summands):
    result = {}
    for summand in summands:
        for key, value in summand.items():
            result[key] = result.get(key, 0) + value
    return {key: value for key, value in result.items() if value != 0}


def scaled(mapping, scalar):
    return {key: scalar * value for key, value in mapping.items() if scalar * value}


def comm(left, right):
    """[left, right]/(2i), hence integer coefficients in a Pauli basis."""
    result = {}
    for lword, lcoef in left.items():
        for rword, rcoef in right.items():
            word, phase = mul_string(lword, rword)
            if phase in (1, 3):
                value = lcoef * rcoef * (1 if phase == 1 else -1)
                result[word] = result.get(word, 0) + value
    return {key: value for key, value in result.items() if value}


def pad(values, left, right):
    return {"I" * left + word + "I" * right: number
            for word, number in values.items()}


def strict(values):
    return {
        word: coef for word, coef in values.items()
        if not word.startswith(IDENTITY) and not word.endswith(IDENTITY)
    }


def hamiltonian(kept):
    inside = {pauli * 2: -2 for pauli in "XYZ"}
    between = {"I" + pauli * 2 + "I": -2 for pauli in "XYZ"}
    for label, word, sign in TRIPLE_TERMS:
        if label in kept:
            between[word + "I"] = sign
            between["I" + word] = sign
    return inside, between


def build_columns(left, right, h):
    h12, h23 = pad(h, 0, 2), pad(h, 2, 0)
    output = []
    for word in (a + b for a, b in product(left, right)):
        first = strict(comm(pad({word: 1}, 0, 2), h23))
        second = strict(comm(pad({word: 1}, 2, 0), h12))
        output.append((first, second))
    return output


def columns_to_matrix(columns, symbol):
    rows = sorted(set().union(*(set(a) | set(b) for a, b in columns)))
    return sp.Matrix([
        [a.get(row, 0) + symbol * b.get(row, 0) for a, b in columns]
        for row in rows
    ]), rows


def obstruction_rhs(h, u):
    leading = comm(pad(h, 0, 2), pad(h, 2, 0))
    fourth = plus(comm(pad(leading, 0, 2), pad(h, 4, 0)),
                  comm(pad(leading, 2, 0), pad(h, 0, 4)))
    assert not strict(fourth)
    return strict(plus(
        comm(leading, pad(h, 0, 2)),
        comm(leading, pad(h, 2, 0)),
        comm(leading, pad(u, 0, 4)),
        comm(leading, pad(u, 2, 2)),
        comm(leading, pad(u, 4, 0)),
    ))


def rank_mod(matrix, prime=1009):
    work = [[int(value) % prime for value in row] for row in matrix.tolist()]
    if not work:
        return 0
    rank = 0
    for column in range(len(work[0])):
        pivot = next((j for j in range(rank, len(work)) if work[j][column]), None)
        if pivot is None:
            continue
        work[pivot], work[rank] = work[rank], work[pivot]
        basis = work[rank]
        inverse = pow(basis[column], -1, prime)
        for j in range(rank + 1, len(work)):
            row = work[j]
            if row[column]:
                multiplier = row[column] * inverse % prime
                for k in range(column, len(row)):
                    row[k] = (row[k] - multiplier * basis[k]) % prime
        rank += 1
        if rank == len(work):
            return rank
    return rank


def commutant_ranks(h):
    ranks = []
    for left, right in ((0, 2), (2, 0)):
        columns = [comm(pad({p: 1}, left, right), h) for p in PAULIS]
        matrix, _ = columns_to_matrix([(col, {}) for col in columns], 0)
        ranks.append(rank_mod(matrix))
    return tuple(ranks)


def matrix_minor(matrix):
    """Produce a minor of generic full column size when rank at u=2 suffices."""
    numeric = matrix.subs(LAMBDA, 2)
    _, row_indices = numeric.T.rref()
    if len(row_indices) != matrix.cols:
        return None
    determinant = matrix[list(row_indices), :].det(method="domain-ge")
    return sp.factor(determinant), row_indices


def staggered_and_witnesses():
    out = []
    for kept in ("AC", "AD", "BC", "BD", "ABC", "ABD", "ACD", "BCD", "ABCD"):
        u, h = hamiltonian(kept)
        base = {}
        for momentum in (1, -1):
            columns = build_columns(PAULIS, PAULIS, h)
            if momentum == 1:
                q = h
            else:
                left = sorted({word[:2] for word in h})
                right = sorted({word[2:] for word in h})
                coeff, _ = columns_to_matrix(build_columns(left, right, h), -1)
                kernel = coeff.nullspace()
                if not kernel:
                    continue
                assert len(kernel) == 1
                vector = kernel[0]
                denominator = sp.ilcm(*[v.q for v in vector])
                q = {a + b: int(value * denominator)
                     for (a, b), value in zip(product(left, right), vector) if value}
            leading = comm(pad(q, 0, 2), pad(h, 2, 0))
            assert leading
            fourth = plus(comm(pad(leading, 0, 2), pad(h, 4, 0)),
                          scaled(comm(pad(leading, 2, 0), pad(h, 0, 4)), momentum))
            assert not strict(fourth)
            b = strict(plus(
                comm(leading, pad(h, 0, 2)), comm(leading, pad(h, 2, 0)),
                comm(leading, pad(u, 0, 4)), comm(leading, pad(u, 2, 2)),
                comm(leading, pad(u, 4, 0)),
            ))
            for k in range(len(columns)):
                a, c = columns[k]
                columns[k] = (plus(a, scaled(c, momentum)), {})
            full, all_labels = columns_to_matrix(columns + [(b, {})], 1)
            singleton = [(label, b[label])
                         for j, label in enumerate(all_labels)
                         if label in b and not any(full[j, :-1])]
            base[str(momentum)] = {
                "q2_generator": q,
                "rank_mod1009": rank_mod(full[:, :-1]),
                "augmented_rank_mod1009": rank_mod(full),
                "zero_row_rhs_witnesses": singleton,
            }
        out.append({"kept": kept, "momentum_sectors": base})
    print(dumps(out, indent=2))



def main():
    start_time, start_cpu = perf_counter(), process_time()
    rows_out = []
    for mask in range(16):
        kept = "".join(letter for j, letter in enumerate("ABCD") if mask & (1 << j))
        u, h = hamiltonian(kept)
        ranks = commutant_ranks(h)
        row = {"kept": kept, "injectivity_ranks_mod1009": ranks}
        if ranks == (15, 15):
            left = sorted({word[:2] for word in h})
            right = sorted({word[2:] for word in h})
            coeff, labels = columns_to_matrix(build_columns(left, right, h), LAMBDA)
            coeff0 = coeff.subs(LAMBDA, 1)
            row["compressed_domain_size"] = coeff.cols
            row["rank_u1_mod1009"] = rank_mod(coeff0)
            row["rank_u1_exact"] = coeff0.rank()
            pivot_result = matrix_minor(coeff)
            if pivot_result is not None:
                determinant, row_indices = pivot_result
                row["generic_minor"] = str(determinant)
                row["minor_rows"] = [labels[k] for k in row_indices]
                row["rank_u_minus1_exact"] = coeff.subs(LAMBDA, -1).rank()
            if row["rank_u1_exact"] == coeff.cols - 1:
                full, _ = columns_to_matrix(
                    build_columns(PAULIS, PAULIS, h) + [(obstruction_rhs(h, u), {})], 1
                )
                row["full_rank_mod1009"] = rank_mod(full[:, :-1])
                row["augmented_rank_mod1009"] = rank_mod(full)
                row["augmentation_has_exact_inconsistency"] = (
                    row["full_rank_mod1009"] == 224
                    and row["augmented_rank_mod1009"] == 225
                )
        rows_out.append(row)
    print(dumps({
        "certificate_rows": rows_out,
        "wall_seconds": perf_counter() - start_time,
        "cpu_seconds": process_time() - start_cpu,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    if '--witnesses' in argv:
        staggered_and_witnesses()
    else:
        main()

