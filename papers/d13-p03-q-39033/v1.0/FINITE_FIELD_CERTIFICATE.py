"""Exact finite checks, using only Python's standard library."""
import json
from collections import defaultdict
from itertools import combinations, product

PRIME = 5
UNITS = range(1, PRIME)
RANGE = range(PRIME)

def span_contains(anchor, vectors):
    """Return whether the last row is in the row span of the preceding rows."""
    rows = [list(v) for v in (*vectors, anchor)]
    width = len(anchor)
    next_row = 0
    for column in range(width):
        pivot = next((i for i in range(next_row, len(vectors))
                      if rows[i][column]), None)
        if pivot is None:
            continue
        rows[pivot], rows[next_row] = rows[next_row], rows[pivot]
        inverse = pow(rows[next_row][column], -1, PRIME)
        pivot_row = [(x * inverse) % PRIME for x in rows[next_row]]
        for i in range(next_row + 1, len(rows)):
            factor = rows[i][column]
            if factor:
                rows[i] = [(x - factor * y) % PRIME
                           for x, y in zip(rows[i], pivot_row)]
        next_row += 1
    return not any(rows[-1])

def projective_points(dimension):
    """One vector per direction, with first nonzero entry 1."""
    for i in range(dimension):
        for suffix in product(RANGE, repeat=dimension - i - 1):
            yield (0,) * i + (1,) + suffix

def finds_clique(edges, target):
    """Exact clique decision. Each colour is an independent set."""
    nodes = 0

    def colour_order(candidates):
        order = []
        bounds = []
        colour = 0
        while candidates:
            colour += 1
            spare = candidates
            while spare:
                bit = spare & -spare
                i = bit.bit_length() - 1
                order.append(i)
                bounds.append(colour)
                candidates ^= bit
                spare &= ~bit & ~edges[i]
        return order, bounds

    def search(candidates, need):
        nonlocal nodes
        nodes += 1
        if need == 0:
            return True
        order, bounds = colour_order(candidates)
        for i, bound in zip(reversed(order), reversed(bounds)):
            if bound < need:
                return False
            if search(candidates & edges[i], need - 1):
                return True
            candidates ^= 1 << i
        return False

    found = search((1 << len(edges)) - 1, target)
    return found, nodes

def projected_rank_four():
    anchor = (1, 0, 0, 0)
    frame = [(0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 1, 1, 1)]
    frame_directions = {point[1:] for point in frame}
    frame_pairs = list(combinations(frame, 2))
    vertices = []
    for direction in projective_points(3):
        if direction in frame_directions:
            continue
        for height in RANGE:
            point = (height,) + direction
            if all(not span_contains(anchor, (point, *pair)) for pair in frame_pairs):
                vertices.append(point)

    edges = [0] * len(vertices)
    for i, j in combinations(range(len(vertices)), 2):
        u, v = vertices[i], vertices[j]
        if u[1:] == v[1:]:
            continue
        if all(not span_contains(anchor, (u, v, p)) for p in frame):
            edges[i] |= 1 << j
            edges[j] |= 1 << i

    found, nodes = finds_clique(edges, 11)
    assert not found, "Rank-four test did not exclude 15 other points."
    return {"vertices": len(vertices),
            "edges": sum(edge.bit_count() for edge in edges) // 2,
            "target": 11, "nodes": nodes, "found": found}

ORIGIN = (1, 0, 0, 0)
BASIS = ((1, 0, 0), (0, 1, 0), (0, 0, 1))

def legal_triple(*points):
    return not span_contains(ORIGIN, tuple((1,) + point for point in points))

def moment(point):
    x, y, z = point
    return (x * y % PRIME, x * z % PRIME, y * z % PRIME,
            x * (x - 1) % PRIME, y * (y - 1) % PRIME, z * (z - 1) % PRIME)

def add_vectors(*vectors, sign=1):
    return tuple(sign * sum(column) % PRIME for column in zip(*vectors))

def quadratic_checks():
    originals = {(0, 0, 0), *BASIS}
    basis_pairs = list(combinations(BASIS, 2))
    points = [point for point in product(RANGE, repeat=3)
              if point not in originals
              and all(legal_triple(point, *pair) for pair in basis_pairs)]
    weighted = [[tuple(c * x % PRIME for x in moment(point)) for c in UNITS]
                for point in points]
    permitted = [set() for _ in points]
    pairs = defaultdict(list)
    for i, j in combinations(range(len(points)), 2):
        if not all(legal_triple(points[i], points[j], axis) for axis in BASIS):
            continue
        permitted[i].add(j)
        permitted[j].add(i)
        for c in UNITS:
            # A common nonzero rescaling fixes the first selected
            # nonbasis weight at 1 in each complete support.
            value = add_vectors(weighted[i][0], weighted[j][c - 1])
            pairs[value].append((i, j, c))

    report = {}
    for tail_size in (2, 3):
        tails = mass_tests = passing = 0
        for tail in combinations(range(2, len(points)), tail_size):
            if not all(j in permitted[i] for i, j in combinations(tail, 2)):
                continue
            if tail_size == 3 and not legal_triple(*(points[i] for i in tail)):
                continue
            tails += 1
            for tail_weights in product(UNITS, repeat=tail_size):
                target = add_vectors(*(weighted[i][c - 1] for i, c in zip(tail, tail_weights)),
                                     sign=-1)
                for i, j, c in pairs.get(target, ()):
                    if j >= tail[0]:
                        continue
                    if not all(k in permitted[i] and k in permitted[j] for k in tail):
                        continue
                    outside = tuple(points[x] for x in (i, j, *tail))
                    weights = (1, c, *tail_weights)
                    axis_weights = tuple(-sum(w * v[t] for w, v in zip(weights, outside)) % PRIME
                                         for t in range(3))
                    anchor_weight = -(sum(weights) + sum(axis_weights)) % PRIME
                    if not all(axis_weights) or not anchor_weight:
                        continue
                    mass_tests += 1
                    if not all(legal_triple(*triple) for triple in combinations(outside, 3)):
                        continue
                    passing += 1
        size = 1 + len(BASIS) + 2 + tail_size
        assert passing == 0, f"Found a relative-distance-four quadratic set at size {size}."
        report[size] = {"available_nonbasis_points": len(points),
                        "compatible_tails": tails, "nonzero_weight_candidates": mass_tests,
                        "passing": passing}
    return report

if __name__ == "__main__":
    print(json.dumps({"projected_rank_four": projected_rank_four(),
                      "quadratic_residuals": quadratic_checks()}, indent=2))
