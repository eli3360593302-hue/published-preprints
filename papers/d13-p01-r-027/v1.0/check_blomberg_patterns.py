"""Independent of candidate integer size. Python 3, no packages."""
from collections import deque

# Entries are (name, initial prefix, claimed period), from PDSC §7.4.
PATTERNS = [
    ("A1", "18141", 2), ("A2", "18146", 2), ("A3", "18151", 2),
    ("A4", "18157", 2), ("A5", "18161", 2), ("A6", "18168", 2),
    ("A7", "18171", 2), ("A8", "18179", 2), ("A9", "18181", 2),
    ("B1", "66661", 3), ("B2", "66666", 3), ("B3", "66678", 3),
    ("B4", "66691", 3), ("C1", "18121", 4), ("C2", "18124", 4),
    ("D1", "18111", 6), ("D2", "18113", 6), ("D3", "18131", 6),
    ("E1", "66642", 6), ("E2", "66681", 6), ("F", "222222", 9),
    ("G", "66651", 12), ("H", "18101", 18), ("I", "101088", 53),
]
SEEDS = tuple(seed for name, seed, period in PATTERNS)


def step(word):
    return "".join(str(int(a) + int(b)) for a, b in zip(word, word[1:]))


def verify_patterns():
    phases = set()
    for name, seed, period in PATTERNS:
        word = seed
        for _ in range(period):
            word = step(word)[:64]
        assert word.startswith(seed) and len(word) > len(seed), name
        for _ in range(80):
            if len(word) >= 32:
                break
            for _ in range(period):
                word = step(word)[:64]
        assert word.startswith(seed)
        for _ in range(period):
            assert len(word) >= 7 and word[:7] not in phases, name
            phases.add(word[:7])
            word = step(word)[:64]
    print("distinct phases", len(phases))


def permitted_next_digits(word):
    return "0123456789" if word[-1] == "1" else "123456789"


def possible_images(word):
    prefix = step(word)
    if len(prefix) >= len(word):
        return {prefix[:len(word)]}
    return {prefix + str(int(word[-1]) + int(d))[0]
            for d in permitted_next_digits(word)}


def trim(states):
    incoming = {s: [] for s in states}
    outgoing = {}
    for s in states:
        outgoing[s] = possible_images(s) & states
        for t in outgoing[s]:
            incoming[t].append(s)
    indegree = {s: len(incoming[s]) for s in states}
    outdegree = {s: len(outgoing[s]) for s in states}
    queue = deque(s for s in states if not indegree[s] or not outdegree[s])
    while queue:
        s = queue.popleft()
        if s not in states:
            continue
        states.remove(s)
        for t in outgoing[s]:
            indegree[t] -= 1
            if not indegree[t]:
                queue.append(t)
        for t in incoming[s]:
            outdegree[t] -= 1
            if not outdegree[t]:
                queue.append(t)
    return states


def exhaust():
    surviving = set("123456789")
    for width in range(2, 9):
        states = {s + d for s in surviving for d in permitted_next_digits(s)
                  if not (s + d).startswith(SEEDS)}
        before = len(states)
        surviving = trim(states)
        print(width, before, len(surviving))
    assert not surviving


if __name__ == "__main__":
    verify_patterns()
    exhaust()

