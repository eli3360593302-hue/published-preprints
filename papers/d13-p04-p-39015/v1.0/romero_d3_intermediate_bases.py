"""Exact base comparisons at positive excess at most three."""
from romero_d3_3n8_boundary import complete_graphs, numerator, scale_bernstein


def check_base(excess, vertices, edge_count):
    path_order = excess + 2
    candidate = tuple((i, i + 1) for i in range(path_order - 1))
    candidate += tuple((i, i + 1) for i in range(path_order, vertices, 2))
    reference = numerator(vertices, edge_count, candidate)
    checked, equal = 0, 0
    for parts, graph in complete_graphs(vertices, edge_count):
        comparison = tuple(a - b for a, b in zip(numerator(vertices, edge_count, graph), reference))
        coeffs = scale_bernstein(comparison, vertices + edge_count)
        assert min(coeffs) >= 0, (excess, parts, coeffs)
        checked += 1
        equal += int(not any(coeffs))
    assert equal == 1
    return checked, equal


def main():
    counts = [check_base(d, 3*d, 2*d) for d in (1, 2, 3)]
    print("base counts (all unlabeled classes, ties):", counts)


if __name__ == "__main__":
    main()
