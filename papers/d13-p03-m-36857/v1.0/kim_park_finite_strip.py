"""Exact original inequalities for tree orders at most 512 and all m >= 3."""

import argparse
from collections.abc import Iterable


def count_series(max_order: int, cap: int | None) -> tuple[list[int], list[int]]:
    """Return f[0:max_order] and t[0:max_order+1], with unlimited cap if None."""
    largest_forest = max_order - 1
    forests = [1] + [0] * largest_forest
    trees = [0, 1] + [0] * largest_forest
    # The logarithmic derivative of the forest Euler product. The first tree
    # of size one contributes 1 at every positive degree.
    forest_divisors = [0] + [1] * largest_forest

    if cap is None:
        group_divisors = [0] * (largest_forest + 1)
    else:
        groups = [[0] * (largest_forest + 1) for _ in range(cap + 1)]
        groups[0][0] = 1

    for order in range(1, max_order):
        value = sum(
            forest_divisors[index] * forests[order - index]
            for index in range(1, order + 1)
        )
        forests[order], remainder = divmod(value, order)
        assert not remainder

        if cap is None:
            contribution = order * forests[order]
            for index in range(order, max_order, order):
                group_divisors[index] += contribution
            value = sum(
                group_divisors[index] * trees[order - index + 1]
                for index in range(1, order + 1)
            )
            trees[order + 1], remainder = divmod(value, order)
            assert not remainder
        else:
            for number_of_groups in range(1, min(order, cap) + 1):
                value = sum(
                    forests[size] * groups[number_of_groups - cycle][order - size * cycle]
                    for cycle in range(1, number_of_groups)
                    for size in range(1, (order - number_of_groups + cycle) // cycle + 1)
                )
                if order % number_of_groups == 0:
                    value += forests[order // number_of_groups]
                groups[number_of_groups][order], remainder = divmod(value, number_of_groups)
                assert not remainder
            trees[order + 1] = sum(
                groups[number_of_groups][order]
                for number_of_groups in range(1, min(order, cap) + 1)
            )

        tree_size = order + 1
        contribution = tree_size * trees[tree_size]
        for index in range(tree_size, max_order, tree_size):
            forest_divisors[index] += contribution

    return forests, trees


def check_interval(order_range: Iterable[int], min_f, max_f, min_t, max_t) -> int:
    checked = 0
    for n in order_range:
        lower_holds = n < 12 or 2 * max_f[n - 1] < min_t[n]
        upper_holds = max_t[n] < 3 * min_f[n - 1]
        if not (lower_holds and upper_holds):
            raise AssertionError(f"Strict inequalities not certified at n={n}")
        checked += 1
    return checked


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--max-order", type=int, default=512)
    parser.add_argument("--separate-from", type=int, default=8)
    options = parser.parse_args()
    if options.max_order < 1 or options.separate_from < 3:
        parser.error("--max-order must be positive and --separate-from at least 3")
    orders = range(1, options.max_order + 1)

    for cap in range(3, options.separate_from):
        forests, trees = count_series(options.max_order, cap)
        checked = check_interval(orders, forests, forests, trees, trees)
        print(f"m={cap}: {checked} orders checked")

    min_forests, min_trees = count_series(options.max_order, options.separate_from)
    max_forests, max_trees = count_series(options.max_order, None)
    checked = check_interval(orders, min_forests, max_forests, min_trees, max_trees)
    print(f"all m>={options.separate_from}: {checked} orders checked by monotone envelopes")


if __name__ == "__main__":
    main()
