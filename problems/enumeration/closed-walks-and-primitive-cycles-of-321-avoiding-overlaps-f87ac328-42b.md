# Closed walks and primitive cycles of 321-avoiding overlaps

[Read the full proof](../../proof-notes/2026-12-01/enumeration/closed-walks-and-primitive-cycles-of-321-avoiding-overlaps-f87ac328-42b.md)

**Independently checked answer**

## Original problem

Determine the number of closed walks of length d and equivalently primitive d-cycles in the graph G(n,321) of overlapping 321-avoiding permutations.

Vertices are Av_n(321). Each Av_{n+1}(321) word gives a separate directed edge from its standardized length-n prefix to standardized length-n suffix; parallel edges distinct. A closed walk is rooted through its edge-list start, and primitive cycle means exactly d distinct rotations, not simple distinct vertices. Give the original regime n>=d and specify any full n,d extension.

[Ehrenborg–Kitaev–Steingrímsson, Number of cycles in the graph of 312-avoiding permutations, JCTA129 (2015), arXiv:1310.1520v2 Question 8.2 physical p15, definitions §5 and preceding comparison in §1.](https://arxiv.org/pdf/1310.1520v2#page=15)

## Result

**Result.** Formula (2) below gives an exact calculation for all $n,d\ge1$, directly from $d$-periodic binary comparisons and without constructing the permutation overlap graph. When $n>d$, the much smaller explicit sum (5) applies. In particular, if $W(n,d)$ counts the closed walks, then for $n>d\ge2$,

$$
W(n+d,d)-W(n,d)=d\binom{2d-2}{d-2}.
 \tag{1}
$$

This specifies exact affine growth on every residue class of $n$ in that range. The primitive-cycle count follows by divisor inversion.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
