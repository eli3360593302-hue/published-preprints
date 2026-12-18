"""Construct and directly verify a 727-token universal partial word for S_8."""

from collections import Counter, defaultdict
from itertools import permutations
from pathlib import Path
import sys


PHASES = {
    0: {"001", "110"},
    1: {"000", "111"},
    2: {"011", "100"},
    3: {"001", "110"},
}


def rank_word(word):
    order = {value: rank for rank, value in enumerate(sorted(word))}
    return tuple(order[value] for value in word)


def symbol_positions(phase):
    return tuple(position for position in range(8) if position % 4 != phase)


def edges_at(phase):
    positions = symbol_positions(phase)
    for order in permutations(range(6)):
        ranks = dict(zip(positions, order))
        signs = "".join(
            str(int(ranks[position] > ranks[position + 4]))
            for position in range(4)
            if position != phase
        )
        if signs not in PHASES[phase]:
            continue
        prefix = rank_word([ranks[i] for i in positions if i < 7])
        suffix = rank_word([ranks[i] for i in positions if i > 0])
        yield (phase, prefix), ((phase - 1) % 4, suffix), order


def euler_circuit():
    graph = defaultdict(list)
    incoming = Counter()
    for phase in range(4):
        choices = list(edges_at(phase))
        assert len(choices) == 180
        for head, tail, order in choices:
            graph[head].append((head, tail, order))
            incoming[tail] += 1
    assert incoming == Counter({vertex: len(edges) for vertex, edges in graph.items()})
    assert len(graph) == 360

    remaining = {vertex: list(reversed(edges)) for vertex, edges in graph.items()}
    start = min(graph)
    stack = [(start, None)]
    reverse = []
    while stack:
        vertex, previous = stack[-1]
        if remaining[vertex]:
            edge = remaining[vertex].pop()
            stack.append((edge[1], edge))
        else:
            stack.pop()
            if previous is not None:
                reverse.append(previous)
    circuit = list(reversed(reverse))
    assert len(circuit) == 720
    assert circuit[0][0] == circuit[-1][1] == start
    assert all(a[1] == b[0] for a, b in zip(circuit, circuit[1:]))
    return circuit


def literal_word(circuit):
    phase, prefix = circuit[0][0]
    first = [i for i in symbol_positions(phase) if i < 7]
    chronological = [i if i in first else None for i in range(7)]
    increasing = [position for _, position in sorted(zip(prefix, first))]
    for (phase, _), _, order in circuit:
        if 7 % 4 == phase:
            chronological.append(None)
            continue
        position = len(chronological)
        recent = set(chronological[-7:]) - {None}
        surviving = [item for item in increasing if item in recent]
        local_rank = order[-1]
        place = increasing.index(surviving[local_rank]) if local_rank < len(surviving) else len(increasing)
        increasing.insert(place, position)
        chronological.append(position)
    global_rank = {position: rank + 1 for rank, position in enumerate(increasing)}
    return [None if position is None else global_rank[position] for position in chronological]


def verify_literal(word):
    assert len(word) == 727
    assert all((value is None) == (i % 4 == 0) for i, value in enumerate(word))
    assert sorted(value for value in word if value is not None) == list(range(1, 546))
    observed = set()
    for start in range(len(word) - 7):
        window = word[start:start+8]
        unknown = [i for i, value in enumerate(window) if value is None]
        fixed = [i for i, value in enumerate(window) if value is not None]
        assert len(unknown) == 2
        concrete_ranks = rank_word([window[i] for i in fixed])
        for left, right in permutations(range(1, 9), 2):
            available = [i for i in range(1, 9) if i != left and i != right]
            target = [0] * 8
            target[unknown[0]], target[unknown[1]] = left, right
            for position, rank in zip(fixed, concrete_ranks):
                target[position] = available[rank]
            pattern = tuple(target)
            assert pattern not in observed, (start, pattern)
            observed.add(pattern)
    assert len(observed) == 40320
    return len(observed)


def main():
    word = literal_word(euler_circuit())
    payload = " ".join("*" if value is None else str(value) for value in word) + "\n"
    path = Path(__file__).with_name("kpv_wildcard_order8_word.txt")
    if "--make-word" in sys.argv[1:]:
        path.write_text(payload, encoding="ascii", newline="\n")
    data = path.read_text(encoding="ascii")
    witness = [None if value == "*" else int(value) for value in data.split()]
    assert len(witness) == len(word) and witness == word
    count = verify_literal(witness)
    print("360 overlap vertices; 720 edges; 727 literal entries; 40320 distinct completions.")
    assert count == 40320


if __name__ == "__main__":
    main()

