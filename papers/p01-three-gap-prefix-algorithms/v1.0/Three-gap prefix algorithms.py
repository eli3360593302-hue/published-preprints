"""Return (a_33(n), b_33(n)) for every n from 0 through the requested bound."""
import argparse
from itertools import permutations
from math import factorial


def counts_through(bound):
    if bound < 0:
        raise ValueError("bound must be nonnegative")
    if bound == 0:
        return [(1, 1)]

    cap = (bound + 2) // 3
    base = cap + 1
    tag_powers = (1, 7, 49)
    tag_range = 343
    factorials = [factorial(k) for k in range(base)]
    table_size = base**5 * tag_range

    def address(lengths, blocks, tags):
        index = lengths[0] * base + lengths[1]
        for count in blocks:
            index = index * base + count
        return index * tag_range + tags

    def decode(index, total):
        packed, tags = divmod(index, tag_range)
        packed, blocks2 = divmod(packed, base)
        packed, blocks1 = divmod(packed, base)
        packed, blocks0 = divmod(packed, base)
        length0, length1 = divmod(packed, base)
        lengths = (length0, length1, total - length0 - length1)
        return lengths, (blocks0, blocks1, blocks2), tags

    layer = [None] * table_size
    active = [0]
    layer[0] = (1, 1)
    answer = [(1, 1)]

    for value in range(1, bound + 1):
        step = tag_powers[(value - 1) % 3]
        next_layer = [None] * table_size
        next_active = []

        def add(lengths, blocks, tags, signed, absolute):
            index = address(lengths, blocks, tags)
            previous = next_layer[index]
            if previous is None:
                next_layer[index] = (signed, absolute)
                next_active.append(index)
            else:
                next_layer[index] = (previous[0] + signed, previous[1] + absolute)

        for index in active:
            signed, absolute = layer[index]
            if signed == absolute == 0:
                continue
            lengths, blocks, tags = decode(index, value - 1)
            previous_tag = (tags // step) % 7
            for chamber in range(3):
                if lengths[chamber] == cap:
                    continue
                next_lengths = list(lengths)
                next_lengths[chamber] += 1
                next_blocks = list(blocks)
                next_blocks[chamber] += 1
                next_tag = 2 * chamber + 1
                add(next_lengths, next_blocks, tags + (next_tag - previous_tag) * step,
                    signed, absolute)

            if previous_tag:
                chamber = (previous_tag - 1) // 2
                if lengths[chamber] < cap:
                    next_lengths = list(lengths)
                    next_lengths[chamber] += 1
                    next_tag = 2 * chamber + 2
                    orientation_factor = 2 if previous_tag % 2 else 1
                    add(next_lengths, blocks, tags + (next_tag - previous_tag) * step,
                        -signed, -orientation_factor * absolute)

        layer, active = next_layer, next_active
        capacity = tuple((value + 2 - chamber) // 3 for chamber in range(3))
        signed_count = absolute_count = 0
        for index in active:
            lengths, blocks, _ = decode(index, value)
            if lengths == capacity:
                weight = factorials[blocks[0]] * factorials[blocks[1]] * factorials[blocks[2]]
                signed, absolute = layer[index]
                signed_count += weight * signed
                absolute_count += weight * absolute
        answer.append((signed_count, absolute_count))

    return answer


def check_small():
    through = counts_through(8)
    for n, expected in enumerate(through):
        signed = absolute = 0
        for permutation in permutations(range(n)):
            differences = [right - left for left, right in zip(permutation, permutation[3:])]
            signed += 3 not in differences
            absolute += all(abs(difference) != 3 for difference in differences)
        assert (signed, absolute) == expected, (n, (signed, absolute), expected)
    print("Literal exhaustive checks passed for n=0..8.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("bound", type=int, help="largest permutation size")
    parser.add_argument("--check", action="store_true", help="also check by enumeration through 8")
    args = parser.parse_args()
    if args.check:
        check_small()
    for n, (signed, absolute) in enumerate(counts_through(args.bound)):
        print(n, signed, absolute)

