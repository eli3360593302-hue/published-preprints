"""Explicit phase lift from two half-sized Latin fibres on four letters."""
from collections import Counter, defaultdict, deque
from itertools import product

STAR = -1
BASE = (0, 0, 1, STAR, 1, 1, 0, STAR)
A = tuple(range(4))
N = 8


def chi(u, v):
    return ((u + v) % 4) // 2


def build():
    arcs = set()
    for j in range(8):
        phase_word = tuple(BASE[(j+i) % 8] for i in range(4))
        options = [((STAR, STAR),) if x == STAR else
                   tuple((u, v) for u in A for v in A if chi(u, v) == x)
                   for x in phase_word]
        for columns in product(*options):
            window = tuple(u for u, v in columns) + tuple(v for u, v in columns)
            arcs.add(window)
    return arcs


def witness(arcs):
    adjacency = defaultdict(list)
    indeg, outdeg = Counter(), Counter()
    for arc in sorted(arcs, reverse=True):
        src, dst = arc[:-1], arc[1:]
        adjacency[src].append((dst, arc[-1]))
        indeg[dst] += 1
        outdeg[src] += 1
    assert indeg == outdeg
    sizes = []
    words = []
    for root in sorted(adjacency):
        if not adjacency[root]:
            continue
        stack = [(root, None)]
        terminal = []
        while stack:
            current, last = stack[-1]
            if adjacency[current]:
                stack.append(adjacency[current].pop())
            else:
                terminal.append(last)
                stack.pop()
        word = tuple(reversed(terminal[:-1]))
        sizes.append(len(word))
        words.append(word)
    return sizes, words


def literal(word, arcs):
    assert len(word) == 4**6 and word.count(STAR) == 4**6//4
    wraps = word + word[:N-1]
    covers = set()
    visited = set()
    for q in range(len(word)):
        win = wraps[q:q+N]
        assert win in arcs and win not in visited
        visited.add(win)
        assert win.count(STAR) == 2
        star = [i for i,x in enumerate(win) if x == STAR]
        for u,v in product(A, repeat=2):
            filled = list(win)
            filled[star[0]], filled[star[1]] = u,v
            value = tuple(filled)
            assert value not in covers
            covers.add(value)
    assert len(covers) == len(A)**N and visited == arcs


if __name__ == "__main__":
    arcs = build()
    print("arc count", len(arcs))
    sizes, words = witness(arcs)
    print("component sizes", sorted(sizes, reverse=True))
    if len(sizes) == 1:
        literal(words[0], arcs)
        print("WITNESS VERIFIED")
        print("".join("*" if x == STAR else str(x) for x in words[0]))
