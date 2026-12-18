"""Exact fixed-budget comparison for the small boundary Romero graph."""
from functools import lru_cache
from itertools import combinations, permutations, product
from math import comb


def key(n, edges):
    by_degree = {}
    for v in range(n):
        by_degree.setdefault(sum(v in edge for edge in edges), []).append(v)
    groups = [by_degree[d] for d in sorted(by_degree)]
    best = None
    for order in product(*(permutations(group) for group in groups)):
        relabel = {v: i for i, v in enumerate(sum(order, ()))}
        image = tuple(sorted(tuple(sorted((relabel[u], relabel[v]))) for u, v in edges))
        if best is None or image < best:
            best = image
    return n, best


def component_lists(max_edges):
    layers = [{(1, ())}]
    for _ in range(max_edges):
        next_layer = set()
        for v, edges in layers[-1]:
            for u in range(v):
                next_layer.add(key(v + 1, edges + ((u, v),)))
            for pair in set(combinations(range(v), 2)) - set(edges):
                next_layer.add(key(v, edges + (pair,)))
        layers.append(next_layer)
    return layers


def complete_graphs(v, e):
    layers = component_lists(e)
    print("connected classes by edge count", [len(layer) for layer in layers])
    choices = sorted((len(edges), n, edges) for layer in layers for n, edges in layer)
    def choose(vertices_left, edges_left, first, chosen):
        if vertices_left == 0:
            if edges_left == 0:
                yield tuple(chosen)
            return
        for i in range(first, len(choices)):
            k, n, edges = choices[i]
            if k > edges_left:
                break
            if n <= vertices_left:
                yield from choose(vertices_left - n, edges_left - k, i, chosen + [(n, edges)])
    for parts in choose(v, e, 0, []):
        offset = 0
        whole = []
        for n, edges in parts:
            whole.extend((u + offset, w + offset) for u, w in edges)
            offset += n
        yield parts, tuple(whole)


def bipartite_components(edges):
    missing = set(sum(edges, ()))
    colors = {}
    number = 0
    while missing:
        root = missing.pop()
        colors[root] = 0
        number += 1
        frontier = [root]
        while frontier:
            u = frontier.pop()
            for a, b in edges:
                v = b if a == u else a if b == u else -1
                if v < 0:
                    continue
                other = 1 - colors[u]
                if v in colors:
                    if colors[v] != other:
                        return 0
                else:
                    colors[v] = other
                    missing.remove(v)
                    frontier.append(v)
    return number


def numerator(v, e, edges):
    coeff = [0] * (v + e + 1)
    for k in range(e + 1):
        for selection in combinations(edges, k):
            c = bipartite_components(selection)
            if c == 0 and selection:
                continue
            w = len(set(sum(selection, ())))
            for i in range(v - w + 1):
                coeff[k + w + i] += (-1)**k * 2**c * comb(v - w, i)
    return tuple(coeff)


def scale_bernstein(coeff, n):
    # (1+t)^n f(t/(1+t)), with t=p/(1-p).
    return tuple(sum(coeff[i] * comb(n - i, j - i) for i in range(min(j, len(coeff) - 1) + 1))
                 for j in range(n + 1))


def main():
    vertices, edge_count = 9, 6
    candidate = tuple((i, i+1) for i in range(4)) + ((5, 6), (7, 8))
    base = numerator(vertices, edge_count, candidate)
    checked, equal, positive = 0, 0, 0
    for parts, graph in complete_graphs(vertices, edge_count):
        polys = numerator(vertices, edge_count, graph)
        diffs = tuple(a - b for a, b in zip(polys, base))
        transformed = scale_bernstein(diffs, vertices + edge_count)
        assert min(transformed) >= 0, (parts, transformed)
        checked += 1
        if not any(transformed):
            equal += 1
        else:
            positive += 1
    assert (checked, equal, positive) == (63, 1, 62)
    print("unlabeled graphs, equal numerator, strictly positive difference on interior:",
          checked, equal, positive)


if __name__ == "__main__":
    main()
