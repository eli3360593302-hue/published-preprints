# Eventual consistency for every interior parameter of the original five-leaf family

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/eventual-consistency-for-every-interior-parameter-of-the-original-five-leaf-family-75c5f13b-519.md)

**Independently checked answer**

## Original problem

For five taxa, the unrooted tree T_1 with splits {1,2}|{3,4,5} and {1,2,3}|{4,5}, i.i.d. r-state symmetric (Neyman/CFN for r=2, JC-type for r=4) site evolution with the two-parameter branch-length family of arXiv:1706.05568 on [0,1/r]^2, and I_k(r) the set of parameters where MP on k-tuple-site data is statistically inconsistent: does Leb(I_k(r)) -> 0 as k -> infinity for r=2 and r=4?

Parameter square [0,1/r]^2 as in arXiv:1706.05568 §2-3; k-tuple sites formed by concatenating k i.i.d. sites into one character over the alphabet of size r^k.

[Section 3, Discussion (arXiv:1706.05568)](https://arxiv.org/abs/1706.05568)

## Result

**Theorem.** Let the true tree have cherries $\{1,2\}$, $\{4,5\}$ and middle leaf $3$, with $p$ on the edges to 1 and 4 and $q$ on all other edges. Under the source's i.i.d. symmetric $N_r$ model, for each $0<p,q<1/r$ the true tree uniquely minimizes the expected unit-cost parsimony score of the $k$-tuple character for all sufficiently large $k$. Consequently the Lebesgue area of the original inconsistency region tends to zero.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
