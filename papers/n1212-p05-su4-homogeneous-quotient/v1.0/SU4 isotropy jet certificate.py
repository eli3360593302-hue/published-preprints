"""Exact modular rank certificate for the Sebald SU(4) homogeneous metric."""
import numpy as np


PRIME = 1009
IMAGINARY_UNIT = next(x for x in range(PRIME) if x * x % PRIME == PRIME - 1)


def inverse_integer(value):
    return pow(int(value) % PRIME, -1, PRIME)


def reduced(matrix):
    """Reduce a matrix, returning its echelon form and pivot row/column indices."""
    matrix = np.array(matrix, dtype=np.int64) % PRIME
    source_rows = list(range(len(matrix)))
    pivot_rows = []
    pivot_cols = []
    for column in range(matrix.shape[1]):
        row = len(pivot_cols)
        candidates = np.flatnonzero(matrix[row:, column])
        if len(candidates) == 0:
            continue
        pivot = row + int(candidates[0])
        source_rows[row], source_rows[pivot] = source_rows[pivot], source_rows[row]
        matrix[[row, pivot]] = matrix[[pivot, row]]
        matrix[row] = matrix[row] * inverse_integer(matrix[row, column]) % PRIME
        factors = matrix[:, column].copy()
        factors[row] = 0
        matrix = (matrix - factors[:, None] * matrix[row]) % PRIME
        pivot_rows.append(source_rows[row])
        pivot_cols.append(column)
    return matrix, pivot_rows, pivot_cols


def inverse_matrix(matrix):
    size = len(matrix)
    reduced_matrix, _, columns = reduced(
        np.hstack((matrix, np.eye(size, dtype=np.int64)))
    )
    assert columns == list(range(size))
    return reduced_matrix[:, size:]


def determinant(matrix):
    matrix = matrix.copy() % PRIME
    value = 1
    for i in range(len(matrix)):
        candidates = np.flatnonzero(matrix[i:, i])
        if not len(candidates):
            return 0
        pivot = i + int(candidates[0])
        if pivot != i:
            matrix[[i, pivot]] = matrix[[pivot, i]]
            value = -value
        value = value * int(matrix[i, i]) % PRIME
        factors = matrix[i + 1:, i] * inverse_integer(matrix[i, i]) % PRIME
        matrix[i + 1:] = (matrix[i + 1:] - factors[:, None] * matrix[i]) % PRIME
    return value


def quaternion_matrix(quaternion):
    a, b, c, d = quaternion
    return np.array([[a + 1j * b, c + 1j * d], [-c + 1j * d, a - 1j * b]])


def sp_element(a=None, c=None, b=None):
    a = np.zeros((2, 2)) if a is None else quaternion_matrix(a)
    c = np.zeros((2, 2)) if c is None else quaternion_matrix(c)
    b = np.zeros((2, 2)) if b is None else quaternion_matrix(b)
    return np.block([[a, b], [-b.conj().T, c]])


def su_element(d=None, t=0, v=None):
    element = np.zeros((3, 3), dtype=complex)
    if d is not None:
        element[:2, :2] = quaternion_matrix(d)
    if v is not None:
        column = quaternion_matrix(v)[:, 0]
        element[:2, 2] = column
        element[2, :2] = -column.conj()
    element += np.diag((1j * t, 1j * t, -2j * t))
    return element


def embed(sp=None, su=None):
    matrix = np.zeros((7, 7), dtype=complex)
    if sp is not None:
        matrix[:4, :4] = sp
    if su is not None:
        matrix[4:, 4:] = su
    assert np.all(matrix.real == matrix.real.astype(np.int64))
    assert np.all(matrix.imag == matrix.imag.astype(np.int64))
    return (matrix.real.astype(np.int64) + IMAGINARY_UNIT * matrix.imag.astype(np.int64)) % PRIME


def homogeneous_basis():
    quaternions = np.eye(4, dtype=np.int64)
    imaginary = quaternions[1:]
    tangent = [
        *[embed(sp=sp_element(a=q)) for q in imaginary],
        *[embed(sp=sp_element(c=q)) for q in imaginary],
        embed(su=su_element(t=1)),
        *[embed(sp=sp_element(b=q)) for q in quaternions],
        *[embed(su=su_element(v=q)) for q in quaternions],
    ]
    isotropy = [embed(sp=sp_element(a=q), su=su_element(d=q)) for q in imaginary]
    return tangent, isotropy


def structure_constants(tangent, isotropy):
    basis = tangent + isotropy
    columns = np.stack([element.reshape(-1) for element in basis], axis=1)
    _, rows, pivots = reduced(columns)
    assert len(pivots) == len(basis)
    inverse = inverse_matrix(columns[rows])
    brackets = np.empty((len(basis), len(basis), len(basis)), dtype=np.int64)
    for i, left in enumerate(basis):
        for j, right in enumerate(basis):
            bracket = (left @ right - right @ left).reshape(-1) % PRIME
            coefficients = inverse @ bracket[rows] % PRIME
            assert np.array_equal(columns @ coefficients % PRIME, bracket)
            brackets[i, j] = coefficients
    return brackets


def metric():
    gram = np.diag([5, 5, 5, 2, 3, 4, 7, 6, 6, 6, 6, 9, 9, 9, 9])
    gram[3:6, 6] = gram[6, 3:6] = inverse_integer(8)
    gram[7:11, 11:15] = gram[11:15, 7:11] = np.eye(4, dtype=np.int64) * inverse_integer(5)
    return gram


def ricci_data(brackets, gram):
    size = len(gram)
    tangent = brackets[:size, :size, :size]
    isotropy = brackets[:size, :size, size:]
    adjoint = brackets[size:, :size, :size]
    inverse = inverse_matrix(gram)
    lowered_brackets = tangent @ gram % PRIME
    connection = np.empty((size, size, size), dtype=np.int64)
    for i in range(size):
        # Columns give Lambda(e_i) e_j for each j.
        lowered = (lowered_brackets[i] - lowered_brackets[:, :, i] + lowered_brackets[:, i].T) % PRIME
        connection[i] = (lowered @ inverse).T * inverse_integer(2) % PRIME
    for operator in connection:
        assert np.all((operator.T @ gram + gram @ operator) % PRIME == 0)
    ricci = np.zeros((size, size), dtype=np.int64)
    for i in range(size):
        for j in range(size):
            curvature = (connection[i] @ connection[j] - connection[j] @ connection[i])
            curvature -= np.einsum("s,sab->ab", tangent[i, j], connection)
            curvature -= np.einsum("s,sba->ab", isotropy[i, j], adjoint)
            ricci[j] += curvature[i]
    ricci %= PRIME
    assert np.array_equal(ricci, ricci.T)
    derivative = np.array([
        (-operator.T @ ricci - ricci @ operator) % PRIME for operator in connection
    ])
    return ricci, derivative


def infinitesimal_action(operator, tensor):
    result = np.zeros_like(tensor)
    for slot in range(tensor.ndim):
        moved = np.moveaxis(tensor, slot, 0)
        contracted = np.tensordot(operator.T, moved, axes=1)
        result += np.moveaxis(contracted, 0, slot)
    return result % PRIME


def main():
    tangent, isotropy = homogeneous_basis()
    size = len(tangent)
    brackets = structure_constants(tangent, isotropy)
    gram = metric()
    ricci, derivative = ricci_data(brackets, gram)
    tensors = (gram, ricci, derivative)
    columns = []
    for i in range(size):
        for j in range(size):
            operator = np.zeros((size, size), dtype=np.int64)
            operator[i, j] = 1
            columns.append(np.concatenate([
                infinitesimal_action(operator, tensor).reshape(-1) for tensor in tensors
            ]))
    system = np.stack(columns, axis=1)
    for action in brackets[size:, :size, :size]:
        assert np.all(system @ action.T.reshape(-1) % PRIME == 0)
    _, rows, pivots = reduced(system)
    assert len(pivots) == size * size - 3
    witness = determinant(system[np.ix_(rows, pivots)])
    assert witness
    print(f"p={PRIME} i={IMAGINARY_UNIT} tangent={size} rows={len(system)} rank={len(pivots)} minor={witness}")


if __name__ == "__main__":
    main()
