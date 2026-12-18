"""Integer certificate for the primary-overlap cover at lambda=391/607."""

NUMERATOR = 391
DENOMINATOR = 607
MAX_LENGTH = 17

# Each pair gives an outer-to-inner word and the missing coordinate of its seed.
TILES = (
    ("0", 0),
    ("0", 2),
    ("1", 2),
    ("01", 0),
    ("01", 2),
    ("10", 1),
    ("10", 2),
    ("010", 0),
    ("011", 0),
    ("011", 1),
    ("011", 2),
    ("100", 0),
    ("100", 1),
    ("100", 2),
    ("0101", 1),
    ("0110", 0),
    ("0111", 0),
    ("0111", 1),
    ("0112", 2),
    ("1000", 0),
    ("1000", 1),
    ("1001", 1),
    ("1002", 2),
    ("01010", 0),
    ("01101", 1),
    ("01102", 2),
    ("01111", 0),
    ("01120", 0),
    ("01121", 1),
    ("10000", 1),
    ("10010", 0),
    ("10012", 2),
    ("10020", 0),
    ("10021", 1),
    ("10101", 1),
    ("010121", 1),
    ("011020", 0),
    ("011021", 1),
    ("011120", 0),
    ("011201", 1),
    ("100021", 1),
    ("100120", 0),
    ("100121", 1),
    ("100210", 0),
    ("101020", 0),
    ("0110121", 1),
    ("0110212", 2),
    ("0111020", 0),
    ("0111021", 1),
    ("0111121", 1),
    ("0111201", 1),
    ("0111202", 2),
    ("0111212", 2),
    ("0112012", 2),
    ("1000020", 0),
    ("1000120", 0),
    ("1000121", 1),
    ("1000202", 2),
    ("1000210", 0),
    ("1000212", 2),
    ("1001020", 0),
    ("1001202", 2),
    ("1002102", 2),
    ("01010120", 0),
    ("01101202", 2),
    ("01111120", 0),
    ("01120120", 0),
    ("01120121", 1),
    ("01120210", 0),
    ("01121020", 0),
    ("10010212", 2),
    ("10020121", 1),
    ("10021020", 0),
    ("10021021", 1),
    ("10021201", 1),
    ("011020120", 0),
    ("011020121", 1),
    ("100121020", 0),
    ("100121021", 1),
    ("0110212102", 2),
    ("0112012012", 2),
    ("0112012102", 2),
    ("1001202012", 2),
    ("1002102012", 2),
    ("1002102102", 2),
    ("01120120120", 0),
    ("01120120121", 1),
    ("01120121020", 0),
    ("01120121021", 1),
    ("10021020120", 0),
    ("10021020121", 1),
    ("10021021020", 0),
    ("011020121201", 1),
    ("100121020210", 0),
    ("01120120121020", 0),
    ("01120121021020", 0),
    ("10021020120121", 1),
    ("10021021020121", 1),
    ("01120120121020210", 0),
    ("01120121021020210", 0),
)


def tile_corner(word, omitted, weights):
    corner = [0, 0, 0]
    for step, digit in enumerate(word):
        corner[int(digit)] += weights[step]
    for coordinate in range(3):
        if coordinate != omitted:
            corner[coordinate] += weights[len(word)]
    return tuple(corner)


def critical_heights(corners, total, radius):
    top = total - 2 * radius
    left_edges = {corner[0] for corner in corners} | {radius}
    right_edges = {corner[1] for corner in corners} | {radius}
    events = {corner[2] for corner in corners}
    events.update(total - left - right for left in left_edges for right in right_edges)
    return [0, *sorted(height for height in events if 0 < height < top), top]


def covers_slice(corners, total, radius, double_height):
    covered = 2 * radius
    target_end = 2 * (total - radius) - double_height
    for left, right, bottom in corners:
        if 2 * bottom > double_height:
            continue
        if 2 * left > covered:
            break
        interval_end = 2 * (total - right) - double_height
        covered = max(covered, interval_end)
        if covered >= target_end:
            return True
    return False


def main():
    p, q = NUMERATOR, DENOMINATOR
    if not 64415 * q < p * 100000 < 64578 * q:
        raise ValueError("parameter lies outside the conjecture interval")
    if len(TILES) != 100 or len(set(TILES)) != len(TILES):
        raise ValueError("expected 100 distinct tiles")
    for word, omitted in TILES:
        if not 1 <= len(word) <= MAX_LENGTH or set(word) - set("012") or omitted not in (0, 1, 2):
            raise ValueError(f"invalid tile: {word}, {omitted}")

    total = q ** (MAX_LENGTH + 1)
    weights = [(q - p) * p**j * q ** (MAX_LENGTH - j) for j in range(MAX_LENGTH + 1)]
    radius = weights[0]
    corners = sorted(tile_corner(word, omitted, weights) for word, omitted in TILES)
    heights = critical_heights(corners, total, radius)
    for slab, (lower, upper) in enumerate(zip(heights, heights[1:]), 1):
        if not covers_slice(corners, total, radius, lower + upper):
            raise ValueError(f"uncovered slab: {slab}, {lower}, {upper}")
    print(f"PASS lambda={p}/{q} tiles={len(TILES)} depth={MAX_LENGTH} exact_slabs={len(heights) - 1}")


if __name__ == "__main__":
    main()
