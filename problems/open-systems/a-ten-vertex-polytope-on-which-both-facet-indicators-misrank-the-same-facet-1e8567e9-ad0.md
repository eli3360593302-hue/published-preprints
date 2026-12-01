# A ten-vertex polytope on which both facet indicators misrank the same facet

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-ten-vertex-polytope-on-which-both-facet-indicators-misrank-the-same-facet-1e8567e9-ad0.md)

**Independently checked answer**

## Original problem

Can one construct a full-dimensional polytope P in R^d, for some integer d >= 3, with facets F_E and F_C (possibly the same facet) such that both indicators give misleading rankings relative to solid-angle strength? Here X is the vertex set of P, C = |X|^{-1} sum_{x in X} x, the extreme-point ratio of a facet F is |X ∩ F|/|X| (larger predicts stronger), its centroid distance is min_{x in F} ||C-x||_2 (smaller predicts stronger), and its solid-angle strength is the fraction of directions from C that meet F. Specifically, can F_E have the largest extreme-point ratio while having the smallest solid-angle strength among P's facets, and F_C have the smallest centroid distance while having the smallest solid-angle strength among those facets?

[Section 9.2](https://arxiv.org/abs/2403.14522)

## Result

, David M. Warme [arXiv:2403.14522v2](https://arxiv.org/pdf/2403.14522v2#page=75), §§3.4, 9.1–9.2. The same facet is uniquely largest in extreme-point ratio, uniquely nearest to the vertex centroid, and uniquely smallest in solid angle from that centroid. This proves the requested simultaneous example in dimension three. It also gives the same misranking under the objective-direction interpretation used in the discussion of §9.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
