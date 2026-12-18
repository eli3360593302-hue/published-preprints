"""Exact certificate for the odd girth of the difference-graph cokernel of J1."""

from collections import Counter, deque
from hashlib import sha256
from pathlib import Path
import json
import re

import numpy as np


ROOT = Path(__file__).resolve().parent
DEGREE = 266
ORDER = 175560
INPUTS = {
    "J1G1-p266B0.g1": "97c0c816fdc559779f49551a69695a765fce39eb8749f94c318421999cdde93b",
    "J1G1-p266B0.g2": "ea9248f1f0dd44be8a50cc2d6f90a1e7863f8b2ed9b7f0401b6339b137f77705",
}
IDENTITY = np.arange(DEGREE, dtype="<u2")


def read_generator(name, digest):
    raw = (ROOT / name).read_bytes()
    assert sha256(raw).hexdigest() == digest
    permutation = IDENTITY.copy()
    for cycle in re.findall(r"\(([^()]+)\)", raw.decode("ascii")):
        points = [int(piece) - 1 for piece in cycle.split(",")]
        permutation[points] = points[1:] + points[:1]
    assert np.array_equal(np.sort(permutation), IDENTITY)
    return permutation


def enumerate_group(generators):
    # Right multiply every element discovered; generation by permutations
    # makes this finite monoid closure equal to the group closure.
    group = np.empty((ORDER, DEGREE), dtype="<u2")
    group[0] = IDENTITY
    seen = {IDENTITY.tobytes()}
    written = 1
    row = 0
    while row < written:
        for generator in generators:
            element = group[row, generator]
            key = element.tobytes()
            if key not in seen:
                assert written < ORDER
                group[written] = element
                seen.add(key)
                written += 1
        row += 1
    assert written == ORDER
    return group


def compose_rows(left, right):
    return np.take_along_axis(left, right, axis=1)


def canonical_subgroup(prime, generator):
    current = generator
    key = current.tobytes()
    for _ in range(2, prime):
        current = generator[current]
        key = min(key, current.tobytes())
    return prime, key


def difference_graph(group):
    edges = set()
    element_counts = Counter()
    for offset in range(0, len(group), 2048):
        g = group[offset : offset + 2048]
        g2 = compose_rows(g, g)
        g3 = compose_rows(g2, g)
        g5 = compose_rows(g3, g2)
        powers = {2: g2, 3: g3, 5: g5}
        pair_powers = {
            (2, 3): compose_rows(g3, g3),
            (2, 5): compose_rows(g5, g5),
            (3, 5): compose_rows(compose_rows(g5, g5), g5),
        }
        for (p, q), composite in pair_powers.items():
            rows = np.flatnonzero(
                np.all(composite == IDENTITY, axis=1)
                & np.any(powers[p] != IDENTITY, axis=1)
                & np.any(powers[q] != IDENTITY, axis=1)
            )
            element_counts[p * q] += len(rows)
            for i in rows:
                u = canonical_subgroup(p, powers[q][i])
                v = canonical_subgroup(q, powers[p][i])
                edges.add((u, v))
    vertices = sorted({vertex for edge in edges for vertex in edge})
    vertex_ids = {vertex: i for i, vertex in enumerate(vertices)}
    adjacency = [set() for _ in vertices]
    for u, v in edges:
        i, j = vertex_ids[u], vertex_ids[v]
        adjacency[i].add(j)
        adjacency[j].add(i)
    return vertices, adjacency, element_counts


def shortest_odd_walk(adjacency, root):
    start = (root, 0)
    finish = (root, 1)
    previous = {start: None}
    todo = deque([start])
    while todo:
        vertex, parity = todo.popleft()
        state = (vertex, parity)
        if state == finish:
            walk = []
            while state is not None:
                walk.append(state[0])
                state = previous[state]
            return walk[::-1]
        for neighbor in sorted(adjacency[vertex]):
            following = (neighbor, 1 - parity)
            if following not in previous:
                previous[following] = state
                todo.append(following)
    raise AssertionError("the root has no closed odd walk")


def main():
    generators = [read_generator(name, digest) for name, digest in INPUTS.items()]
    group = enumerate_group(generators)
    vertices, adjacency, element_counts = difference_graph(group)
    part_sizes = Counter(prime for prime, _ in vertices)
    assert part_sizes == {2: 1463, 3: 2926, 5: 2926}
    expected_degrees = {2: 16, 3: 6, 5: 4}
    assert all(len(adjacent) == expected_degrees[vertices[i][0]]
               for i, adjacent in enumerate(adjacency))
    assert len({frozenset(adjacent) for adjacent in adjacency}) == len(vertices)
    assert all(vertices[i][0] != vertices[j][0]
               for i, neighbors in enumerate(adjacency) for j in neighbors)

    roots = {prime: next(i for i, vertex in enumerate(vertices) if vertex[0] == prime)
             for prime in part_sizes}
    walks = {prime: shortest_odd_walk(adjacency, root) for prime, root in roots.items()}
    cycle = min(walks.values(), key=len)
    assert len(set(cycle[:-1])) == len(cycle) - 1
    assert cycle[0] == cycle[-1]
    assert all(v in adjacency[u] for u, v in zip(cycle, cycle[1:]))
    print(json.dumps({
        "group_order": len(group),
        "composite_order_counts": dict(element_counts),
        "part_sizes": dict(part_sizes),
        "degree_by_prime": expected_degrees,
        "edge_counts": dict(Counter(
            str(vertices[i][0] * vertices[j][0])
            for i, neighbors in enumerate(adjacency) for j in neighbors if i < j)),
        "shortest_closed_odd_walk_from_each_prime": {
            prime: len(walk) - 1 for prime, walk in walks.items()},
        "odd_girth": len(cycle) - 1,
        "cycle": [{"id": i, "prime": vertices[i][0],
                   "representative_sha256": sha256(vertices[i][1]).hexdigest()}
                  for i in cycle],
    }, indent=2))


if __name__ == "__main__":
    main()
