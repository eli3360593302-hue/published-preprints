"""Check completeness of graph6 representatives using Burnside and canonical labels."""
import hashlib
import json
from collections import Counter
from itertools import combinations, permutations, product
from math import factorial, gcd, prod
from pathlib import Path
from verify import decode, vertices


def partitions(n, least=1):
    if n == 0:
        yield ()
    for k in range(least, n + 1):
        for rest in partitions(n - k, k):
            yield (k,) + rest


def burnside(n):
    total = 0
    for lengths in partitions(n):
        class_divisor = prod(k**frequency * factorial(frequency)
                             for k, frequency in Counter(lengths).items())
        num_permutations = factorial(n) // class_divisor
        edge_orbits = sum(k//2 for k in lengths)
        edge_orbits += sum(gcd(k,l) for k,l in combinations(lengths, 2))
        total += num_permutations * (1 << edge_orbits)
    count, remainder = divmod(total, factorial(n))
    assert remainder == 0
    return count


def stable_cells(adj):
    colors = [0] * len(adj)
    while True:
        signatures = [(colors[v], tuple(sorted(colors[w] for w in vertices(mask))))
                      for v, mask in enumerate(adj)]
        indexes = {signature: i for i, signature in enumerate(sorted(set(signatures)))}
        better = [indexes[signature] for signature in signatures]
        if better == colors:
            return [tuple(v for v,c in enumerate(colors) if c == k)
                    for k in range(len(indexes))]
        colors = better


def canonical(adj):
    best = 1 << (len(adj) * (len(adj)-1) // 2)
    for blocks in product(*(tuple(permutations(cell)) for cell in stable_cells(adj))):
        order = [vertex for block in blocks for vertex in block]
        word = 0
        for j, dst in enumerate(order):
            mask = adj[dst]
            for i in range(j):
                word = 2*word + ((mask >> order[i]) & 1)
        best = min(best, word)
    return best


def main():
    root = Path(__file__).resolve().parent
    out = {}
    for n in range(2,9):
        data = (root / f"graph{n}.g6").read_bytes()
        graphs = [decode(line) for line in data.splitlines()]
        assert all(len(adj) == n for adj in graphs)
        burnside_count = burnside(n)
        canonical_words = {canonical(adj) for adj in graphs}
        assert len(graphs) == len(canonical_words) == burnside_count
        out[n] = {'number': burnside_count, 'input_sha256': hashlib.sha256(data).hexdigest()}
        print(n, len(graphs), burnside_count, flush=True)
    (root / "CORPUS_CHECKED.json").write_text(json.dumps(out,indent=2)+"\n")
    print("GRAPH CORPUS COMPLETE VERIFIED")


if __name__ == "__main__":
    main()

