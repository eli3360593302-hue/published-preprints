"""Exact counterexample to the proposed Catalan count on cyclic maximal tubings."""
from collections import Counter, deque
from functools import cache
from math import comb
import argparse
import json


@cache
def path_trees(interval):
    if not interval:
        return (None,)
    trees = []
    for j, root in enumerate(interval):
        for left in path_trees(interval[:j]):
            for right in path_trees(interval[j + 1:]):
                trees.append((root, tuple(child for child in (left, right)
                                          if child is not None)))
    return tuple(trees)


def proper_tube_tops(tree):
    """Maps each proper tube's bit mask to its unique top vertex."""
    def visit(node):
        root, children = node
        mask = 1 << (root - 1)
        for child in children:
            child_mask = visit(child)
            assert not mask & child_mask
            mask |= child_mask
        tops[mask] = root
        return mask

    tops = {}
    full = visit(tree)
    del tops[full]
    return tops


def catalog(n):
    result = []
    for root in range(1, n + 1):
        # The connected remainder is a path in its cyclic physical order.
        interval = tuple(range(root + 1, n + 1)) + tuple(range(1, root))
        for child in path_trees(interval):
            result.append(proper_tube_tops((root, (child,))))
    return result


def covers(catalog, n):
    below = [[] for _ in catalog]
    above = [[] for _ in catalog]
    pairings = {}
    settled = set()
    for t, tops in enumerate(catalog):
        assert len(tops) == n - 1
        for tube in tops:
            signature = tuple(k for k in sorted(tops) if k != tube)
            # A third vertex on this edge would violate the definition.
            assert signature not in settled
            if signature not in pairings:
                pairings[signature] = t, tops[tube]
                continue
            other, other_top = pairings.pop(signature)
            settled.add(signature)
            top = tops[tube]
            assert top != other_top and t != other
            lo, hi = (t, other) if top < other_top else (other, t)
            below[hi].append(lo)
            above[lo].append(hi)
    assert not pairings
    assert len(settled) == (n - 1) * len(catalog) // 2
    return below, above


def bottom_and_depths(below, above):
    indegree = list(map(len, below))
    queue = deque(i for i, degree in enumerate(indegree) if not degree)
    assert len(queue) == 1
    position = {}
    order = []
    lower = {}
    depths = {}
    while queue:
        t = queue.popleft()
        position[t] = len(order)
        order.append(t)
        bits = 1 << position[t]
        if not below[t]:
            depths[t] = 0
        else:
            common = (1 << position[t]) - 1
            for s in below[t]:
                bits |= lower[s]
                common &= lower[s]
            assert common
            greatest = order[common.bit_length() - 1]
            # A greatest common lower bound has precisely this lower ideal.
            assert lower[greatest] == common
            depths[t] = 1 + depths[greatest]
        lower[t] = bits
        for hi in above[t]:
            indegree[hi] -= 1
            if not indegree[hi]:
                queue.append(hi)
    assert len(order) == len(below)
    return depths


def catalan(n):
    return comb(2 * n, n) // (n + 1)


def evaluate(n):
    tubings = catalog(n)
    assert len({frozenset(t) for t in tubings}) == len(tubings)
    assert len(tubings) == comb(2*n - 2, n - 1)
    below, above = covers(tubings, n)
    counts = Counter(bottom_and_depths(below, above).values())
    predicted = catalan(n) - 2*catalan(n - 1) + catalan(n - 2)
    return dict(n=n, tubings=len(tubings), covers=sum(map(len, below)),
                maximum=max(counts), at_n_minus_one=counts[n - 1],
                catalan_prediction=predicted, by_time=sorted(counts.items()))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("n", type=int)
    args = parser.parse_args()
    if args.n < 3:
        parser.error("the cycle has at least three vertices")
    print(json.dumps(evaluate(args.n), sort_keys=True))
