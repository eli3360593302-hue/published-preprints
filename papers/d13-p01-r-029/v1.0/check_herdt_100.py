"""Exact decimal single-label case n=100, testing the obstruction through order 8."""
from itertools import combinations_with_replacement


def digit_sum(value):
    return sum(map(int, str(value)))


def partitions(total, size, least=1):
    if size == 0:
        if total == 0:
            yield ()
        return
    low = max(least, total - 18 * (size - 1))
    for value in range(low, min(18, total // size) + 1):
        for tail in partitions(total - value, size - 1, value):
            yield (value,) + tail


# On at most eight vertices a label cannot exceed 189.
masks = [sum(1 << x for x in range(190) if digit_sum(x) == s) for s in range(19)]


def feasible(weights, paid):
    if not weights:
        return True
    for i, value in enumerate(weights):
        possible = 1 << paid[i]
        for other in weights[:i] + weights[i + 1:]:
            possible |= possible << other
        if not (possible & masks[value]):
            return False
    for subset in range(1 << (len(weights) - 1)):
        incoming = sum(v for j, v in enumerate(weights[1:]) if (subset >> j) & 1)
        if digit_sum(paid[0] + incoming) != weights[0]:
            continue
        updated = tuple(x + weights[0] * ((subset >> j) & 1)
                        for j, x in enumerate(paid[1:]))
        if feasible(weights[1:], updated):
            return True
    return False


for order in (7, 8):
    for degree in range(6, order):
        count = 0
        for neighbors in partitions(100, degree):
            for others in combinations_with_replacement(range(1, 19), order - 1 - degree):
                count += 1
                paid = (1,) * degree + (0,) * len(others)
                assert not feasible(neighbors + others, paid)
        print(order, degree, count)

