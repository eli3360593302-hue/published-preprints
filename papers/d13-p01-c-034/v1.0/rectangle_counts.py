from itertools import combinations, product

def counts(a, c, content=None):
    h = [4]*a + [3]*c
    triples = list(combinations(range(len(h)), 3))
    left = right = 0
    for w in product(*(range(1, z+1) for z in h)):
        if content is not None:
            if tuple(w.count(x) for x in range(1, 5)) != content:
                continue
        left += not any(w[k] < w[i] < w[j] <= h[k]
                        for i, j, k in triples)
        right += not any(w[j] < w[k] < w[i] <= h[k]
                         for i, j, k in triples)
    return left, right

for size in range(2, 6):
    for a in range(1, size):
        print(a, size-a, counts(a, size-a))
for content in [(1, 1, 2, 1), (1, 2, 1, 1)]:
    print(content, counts(4, 1, content))
