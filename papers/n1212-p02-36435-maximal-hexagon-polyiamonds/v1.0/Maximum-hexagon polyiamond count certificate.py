"""Exact strip counts and independent free-polyiamond comparisons."""

from functools import cache
from itertools import product
import sys


def merge(bounds, new):
    left, right = bounds
    lo, hi = new
    if max(left, lo) < min(right, hi):
        return None
    return min(left, lo), max(right, hi)


def xz_bounds(row, interval):
    lo, hi = interval
    return (lo // 2, hi // 2), (row + (lo + 1) // 2, row + (hi + 1) // 2)


def joinable(lower, upper):
    below = lower[0] // 2, (lower[1] - 1) // 2
    above = (upper[0] + 1) // 2, upper[1] // 2
    return min(below[1], above[1]) == max(below[0], above[0])


def strip_count(size, mode, final=lambda bounds: True):
    """Modes are 'all', 0/1 for vertical mirror, and 'half' for a lower half."""
    if size < 1:
        return 0
    row = -1 if mode == "half" else 0
    direction = -1 if mode == "half" else 1
    cutoff = 6 * size + 8

    def invariant(y, interval):
        return mode in ("all", "half") or sum(interval) == 2 * (mode - y - 1)

    @cache
    def extend(used, y, lo, hi, xlo, xhi, zlo, zhi):
        if used == size:
            return int(final(((xlo, xhi), interval(y, row), (zlo, zhi))))
        result = 0
        new_row = y + direction
        remaining = size - used
        first_start = max(-cutoff, lo - remaining)
        last_start = min(cutoff, hi + 1)
        for start in range(first_start, last_start + 1):
            for stop in range(start, min(cutoff, start + remaining - 1) + 1):
                next_interval = start, stop
                if not invariant(new_row, next_interval):
                    continue
                lower, upper = ((lo, hi), next_interval) if direction > 0 else (next_interval, (lo, hi))
                if not joinable(lower, upper):
                    continue
                xb, zb = xz_bounds(new_row, next_interval)
                xx = merge((xlo, xhi), xb)
                zz = merge((zlo, zhi), zb)
                if xx is not None and zz is not None:
                    result += extend(used + stop - start + 1, new_row, start, stop, *xx, *zz)
        return result

    def interval(a, b):
        return min(a, b), max(a, b)

    if mode == "all":
        start_pairs = [(start, start + length - 1) for start in (0, 1) for length in range(1, size + 1)]
    elif mode == "half":
        start_pairs = [
            (lo, hi)
            for lo in range(2 - size, 2)
            for hi in range(1, lo + size)
        ]
    else:
        center = mode - 1
        start_pairs = [(center - j, center + j) for j in range((size + 1) // 2)]
    return sum(
        extend(hi - lo + 1, row, lo, hi, *xb, *zb)
        for lo, hi in start_pairs
        for xb, zb in [xz_bounds(row, (lo, hi))]
    )


def transform_cut_intervals(bounds, transform):
    """Transform the endpoints of cut levels. Empty cut intervals stay empty."""
    out = []
    for old_axis, sign, offset in transform:
        lo, hi = bounds[old_axis]
        if sign == 1:
            out.append((lo + offset, hi + offset))
        else:
            out.append((offset - hi - 1, offset - lo - 1))
    return tuple(out)


def distinct_cut_sets(*ranges):
    for axis in range(3):
        nonempty = sorted(bounds[axis] for bounds in ranges if bounds[axis][0] < bounds[axis][1])
        if any(left[1] > right[0] for left, right in zip(nonempty, nonempty[1:])):
            return False
    return True


HALF_TURN = ((0, -1, 1), (1, -1, 0), (2, -1, 1))
HORIZONTAL = ((2, 1, 0), (1, -1, 0), (0, 1, 0))
THIRD_TURN = ((2, -1, 1), (0, 1, 0), (1, -1, 1))


def counts(size):
    all_translates = strip_count(size, "all")
    vertical = strip_count(size, 0) + strip_count(size, 1)

    def half_counts(transform):
        return strip_count(
            size // 2,
            "half",
            lambda bounds: distinct_cut_sets(bounds, transform_cut_intervals(bounds, transform)),
        )

    half_turn = 3 * half_counts(HALF_TURN) if size % 2 == 0 else 0
    horizontal = half_counts(HORIZONTAL) if size % 2 == 0 else 0

    def three_pieces(branch):
        x, y, z = branch
        root_and_branch = x, (y[0], 0), z
        r = transform_cut_intervals(root_and_branch, THIRD_TURN)
        rr = transform_cut_intervals(r, THIRD_TURN)
        return distinct_cut_sets(root_and_branch, r, rr)

    third_turn = int(size == 1) * 2
    if size > 1 and size % 3 == 1:
        third_turn = 2 * strip_count(size // 3, "half", three_pieces)
    return all_translates, half_turn, third_turn, horizontal, vertical


def neighbours(cell):
    x, y, down = cell
    direction = 1 if down else -1
    yield x, y, 1 - down
    yield x + direction, y, 1 - down
    yield x, y + direction, 1 - down


def canonical_translation(cells):
    cells = list(cells)
    base_y = min(y for x, y, s in cells)
    base_x = min(x for x, y, s in cells if y == base_y)
    return tuple(sorted((x - base_x, y - base_y, s) for x, y, s in cells))


def vertices(cell):
    x, y, down = cell
    yield x + down, y + down
    yield x + 1, y
    yield x, y + 1


def cell_from_vertices(vertices):
    corners = frozenset(vertices)
    min_x = min(x for x, y in corners)
    min_y = min(y for x, y in corners)
    return min_x, min_y, int((min_x, min_y) not in corners)


def image(cells, transform):
    return canonical_translation(
        cell_from_vertices(transform(*v) for v in vertices(cell)) for cell in cells
    )


def bound_perimeter(cells):
    points = [v for cell in cells for v in vertices(cell)]
    values = [(x, y, x + y) for x, y in points]
    return sum(max(col) - min(col) for col in zip(*values))


def literal_counts(limit):
    level = {((0, 0, 0),), ((0, 0, 1),)}
    transformations = (
        lambda x, y: (-x, -y),
        lambda x, y: (-x - y, x),
        lambda x, y: (x + y, -y),
        lambda x, y: (-x - y, y),
    )

    def rot(x, y):
        return -y, x + y

    def orbit(chain):
        for _ in range(6):
            yield chain
            yield image(chain, transformations[2])
            chain = image(chain, rot)

    for n in range(1, limit + 1):
        extremal = {shape for shape in level if bound_perimeter(shape) == n + 2}
        row = (len(extremal),) + tuple(
            sum(image(tree, transform) == tree for tree in extremal)
            for transform in transformations
        )
        assert all(image(tree, rot) != tree for tree in extremal)
        free = len({min(orbit(tree)) for tree in extremal})
        yield n, row, free
        if n < limit:
            level = {
                canonical_translation(set(chain) | {new})
                for chain in level
                for cell in chain
                for new in neighbours(cell)
                if new not in chain
            }


if __name__ == "__main__":
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    for n, expected, free in literal_counts(limit):
        row = counts(n)
        assert row == expected, (n, expected, row)
        all_translates, half, third, h, v = row
        assert all_translates + half + 2 * third + 3 * h + 3 * v == 12 * free
        print(n, *row, free, flush=True)

