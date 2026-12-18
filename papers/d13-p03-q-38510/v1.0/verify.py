"""Exact finite graph-square fixed-vertex checks for the packets of order at most eight."""
import json
import sys
from functools import reduce
from itertools import combinations
from operator import and_
from pathlib import Path
from time import perf_counter


def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def decode(line):
    n = line[0] - 63
    edges = n * (n - 1) // 2
    assert 2 <= n <= 8 and len(line) == 1 + (edges + 5) // 6
    packed = 0
    for char in line[1:]:
        assert 63 <= char <= 126
        packed = packed * 64 + char - 63
    adj = [0] * n
    bits = 6 * (len(line) - 1)
    for j in range(n):
        for i in range(j):
            bits -= 1
            if (packed >> bits) & 1:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    assert packed & ((1 << bits) - 1) == 0
    return adj


def homomorphisms(adj, target, initial):
    """Separate variables, forward-check every edge at its first endpoint."""
    n = len(adj)
    neigh = [tuple(vertices(mask)) for mask in adj]
    assigned = [-1] * n

    def extend(domains, remaining):
        if remaining == 0:
            yield tuple(assigned)
            return
        source = min(vertices(remaining), key=lambda i: (
            domains[i].bit_count(), -(adj[i] & remaining).bit_count(), i))
        later = remaining ^ (1 << source)
        for image in vertices(domains[source]):
            allowed = target[image]
            new = domains.copy()
            for nb in neigh[source]:
                if (later >> nb) & 1:
                    new[nb] &= allowed
                    if not new[nb]:
                        break
            else:
                assigned[source] = image
                yield from extend(new, later)

    yield from extend(initial, (1 << n) - 1)


def valid(adj, target, f):
    return all((target[f[i]] >> f[j]) & 1
               for i, mask in enumerate(adj) for j in vertices(mask))


def squared(adj):
    n = len(adj)
    return [sum(1 << (n*i+j) for i in vertices(a) for j in vertices(b))
            for a in adj for b in adj]


def fixed_mask(f):
    return sum(1 << i for i, j in enumerate(f) if i == j)


def forbidden_identity(adj):
    full = (1 << len(adj)) - 1
    return [full ^ (1 << i) for i in range(len(adj))]


def classify(adj):
    nofix = next(homomorphisms(adj, adj, forbidden_identity(adj)), None)
    if nofix is not None:
        assert valid(adj, adj, nofix) and not fixed_mask(nofix)
        return 'not_fpp', nofix
    domain = [(1 << len(adj)) - 1] * len(adj)
    fixed = sorted({fixed_mask(f) for f in homomorphisms(adj, adj, domain)})
    assert fixed and all(fixed)
    if all(a & b for a, b in combinations(fixed, 2)):
        return 'diagonal', fixed
    square = squared(adj)
    bad = next(homomorphisms(square, square, forbidden_identity(square)), None)
    if bad is not None:
        assert valid(square, square, bad) and not fixed_mask(bad)
        return 'square_fail', bad
    return 'square_fpp_exact', fixed


def witness():
    labels = "abcduvpqz"
    edges = set()
    for text in ("abcdua", "abcdva"):
        edges |= {tuple(sorted((x, y))) for x, y in zip(text, text[1:])}
    for hub, rim in (("p", "abcdu"), ("q", "abcdv"), ("z", "aduv")):
        edges |= {tuple(sorted((hub, v))) for v in rim}
    adj = [sum(1 << labels.index(y) for y in labels if tuple(sorted((x,y))) in edges)
           for x in labels]
    n = len(adj)
    assert not next(homomorphisms(adj, adj, forbidden_identity(adj)), None)
    fold = str.maketrans({"v":"u","q":"p"})
    swap = str.maketrans(dict(zip("abcduvpq","dcbavuqp")))
    pair = [(y.translate(fold), y.translate(swap)) for x in labels for y in labels]
    pair[-1] = ("p","z")
    h = tuple(n*labels.index(first)+labels.index(second) for first, second in pair)
    sq = squared(adj)
    assert valid(sq, sq, h) and not fixed_mask(h)
    return {'labels': labels, 'edges': sorted(''.join(edge) for edge in edges), 'square_map': h}


def main(root):
    result = {}
    count_expected = {2:2, 3:4, 4:11, 5:34, 6:156, 7:1044, 8:12346}
    for n, expected in count_expected.items():
        start = perf_counter()
        records = (root / f"graph{n}.g6").read_bytes().splitlines()
        assert len(records) == len(set(records)) == expected
        counts = {key:0 for key in ("not_fpp","diagonal","square_fail","square_fpp_exact")}
        positives = []
        for line in records:
            adj = decode(line)
            assert len(adj) == n
            decision, data = classify(adj)
            counts[decision] += 1
            if decision != "not_fpp":
                positives.append([line.decode("ascii"), decision, data])
        common = sum(1 for _, decision, masks in positives
                     if decision == "diagonal" and reduce(and_, masks))
        result[str(n)] = {"counts": counts, "common_fixed_vertex": common,
                          "positives": positives}
        print(n, counts, f"{perf_counter()-start:.3f}s", flush=True)
    result["witness9"] = witness()
    (root / "CHECKED.json").write_text(json.dumps(result, indent=2) + "\n")
    print("GRAPH SQUARE FPP ENUMERATION VERIFIED")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent)

