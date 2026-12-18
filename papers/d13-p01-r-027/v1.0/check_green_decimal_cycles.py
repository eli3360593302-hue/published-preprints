"""Exhaust all possible maximum-potential representatives, in decimal."""
from collections import Counter


def interiors(remaining, previous):
    yield ()
    if previous == 1:
        for rest in interiors(remaining, 0):
            yield (0,) + rest
    for digit in range(1, remaining + 1):
        for rest in interiors(remaining - digit, digit):
            yield (digit,) + rest


def candidates():
    for first in range(1, 10):
        for middle in interiors(9, first):
            prefix = (first,) + middle
            for last in range(0 if prefix[-1] == 1 else 1, 10):
                yield prefix + (last,)


def step(word):
    result = []
    for left, right in zip(word, word[1:]):
        value = left + right
        if value >= 10:
            result.append(1)
            value -= 10
        result.append(value)
    return tuple(result)


def potential(word):
    return 9 * len(word) + sum(word)


def classify(seed):
    ceiling = potential(seed)
    word = seed
    seen = {seed}
    for count in range(1, 201):
        word = step(word)
        if len(word) < 2:
            return "short", count
        if potential(word) > ceiling:
            return "higher", count
        if word == seed:
            return "periodic", count
        if word in seen:
            return "other_cycle", count
        seen.add(word)
    return "unresolved", 200


if __name__ == "__main__":
    totals = Counter()
    deepest = 0
    returns = []
    for seed in candidates():
        status, count = classify(seed)
        totals[status] += 1
        deepest = max(deepest, count)
        if status == "periodic":
            returns.append(("".join(map(str, seed)), count))
        if status == "unresolved" and totals[status] <= 5:
            print("unresolved", seed)
    print(sum(totals.values()), totals, deepest)
    print(sorted(returns))
    assert totals["unresolved"] == 0
    assert set(returns) == ({(str(i), 2) for i in range(991, 1000)} |
                            {(str(i), 2) for i in range(1810, 1819)} |
                            {(str(i), 3) for i in range(121210, 121216)})
