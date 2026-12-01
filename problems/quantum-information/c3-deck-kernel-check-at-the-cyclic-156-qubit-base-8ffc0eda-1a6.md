# C3 deck-kernel check at the cyclic 156-qubit base

**Result with limited scope**

## Original problem

After the binary even-cover refutations, determine whether every connected binary weight-six BB triple cover in the exact Theorem 3.1 family with k_3>k>0 still satisfies d_3≥d.

Fixed h=3, hence one coordinate period triples (other fixed), A and B each three distinct terms both before and after projection, connected base and lift, ordinary full CSS quantum distance. Original Theorem 4.7 upper d_3≤3d is part of prior, with no demand to reprove it.

[arXiv:2511.13560v3 §4.3 Theorems 4.7/4.8 and open k_h≠k subcase preceding Conjecture 1.](https://arxiv.org/html/2511.13560v3#S4.SS3)

## Result

Let p be the physical projection summing over each triple. In $\ker p$, the symbol at each projected qubit is either the zero word or one of the three binary pairs of weight two. Multiplication by x and y moves any selected nonzero symbol of a definite species to one of the two fixed anchored choices. The first program enumerates a chosen anchor plus an XOR of up to two symbols on each side of a syndrome hash and checks against the exact boundary row space. This covers uniformly up to five nonzero symbols (weight ten) after enforcing distinct projected coordinates. The second program handles six symbols by choosing one connected triple in the projected syndrome incidence graph and anchoring one of the three others. Indeed, if a zero-syndrome word splits into more than one connected component in that graph, their syndrome supports are disjoint, so each is a cycle. A nonboundary word has some nonboundary component. With six symbols, that component can be sought in the preceding smaller scan unless all six belong to one component. Every connected graph on six vertices has a path on three distinct vertices, hence there is always an enumerated connected triple. The second hash tests a disjoint connected triple and the anchor plus two further symbols. All arithmetic is exact in GF(2). X/Z distance and projection-zero directions exchange by reflecting the group and switching the two blocks.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
