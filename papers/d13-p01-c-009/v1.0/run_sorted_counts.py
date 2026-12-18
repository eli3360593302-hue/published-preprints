from collections import Counter
from itertools import permutations

counts = Counter()
for middle in permutations([2, 3, 5, 6, 7]):
    w = (1,) + middle + (4,)
    J = [j for j in range(1, 7) if w[j-1] > w[j]]
    starts = [1] + [w[j] for j in J]
    if starts == sorted(starts):
        counts[tuple(7-j for j in J)] += 1
