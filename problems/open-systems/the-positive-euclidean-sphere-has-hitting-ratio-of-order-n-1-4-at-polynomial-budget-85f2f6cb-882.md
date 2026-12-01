# The positive Euclidean sphere has hitting ratio of order $n^{-1/4}$ at polynomial budget

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-positive-euclidean-sphere-has-hitting-ratio-of-order-n-1-4-at-polynomial-budget-85f2f6cb-882.md)

**Independently checked answer**

## Original problem

For every positive integer n, let S^n_+ = {x in R^n : x_i >= 0 for all i and ||x||_2 = 1}. Does there exist a constant tau > 0 and a family of finite sets H^n subseteq S^n_+, with |H^n| bounded by a polynomial in n, such that for every x in S^n_+ there is a v in H^n satisfying x^T v >= tau? Equivalently, can the best polynomial-cardinality hitting ratio for S^n_+ be Omega(1), improving on the Omega(sqrt(ln n/n)) baseline discussed for this setting?

[Section 6, Concluding remarks](https://arxiv.org/abs/2307.15616v2)

## Result

Guan–He–Jiang–Li, [arXiv:2307.15616v2, §6, final paragraph](https://arxiv.org/html/2307.15616v2#S6), also in the [accepted manuscript, final paragraph of §6](https://pure.port.ac.uk/ws/portalfiles/portal/94663728/pnorm_approximate_final.pdf#page=39). Both the query vectors and the hitters are nonnegative and Euclidean unit vectors. For arbitrary sets of polynomial size the exponent $1/4$ is sharp, and a fixed positive hitting ratio needs exponentially many hitters.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
