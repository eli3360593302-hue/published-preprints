# The product-of-perimeters honeycomb conjecture is false

**Independently checked answer**

## Original problem

For every k in N, let D be a k-cell, meaning a connected planar region that is the union of k unit-area regular hexagons from the hexagonal tiling of R^2, and let H denote one such unit-area regular hexagon. Let P_k(D) be the set of k-tuples (Omega_1,...,Omega_k) of pairwise disjoint measurable subsets of D. Is it true that min { product_{i=1}^k H^1(partial^* Omega_i) : (Omega_1,...,Omega_k) in P_k(D), |Omega_i|=1 for every i=1,...,k } = (H^1(partial H))^k, where partial^* Omega_i denotes the reduced boundary?

[Section 1.1, Conjecture 4](https://arxiv.org/abs/1706.05506v1)

## Result

Choose

$$
\delta=10^{-4},\qquad x=\delta^2,\qquad N=10^{12},\qquad
M=(1-x)N-3=N-10003,\qquad b=(1-x)^{-1/2}.
$$

Since $(1+x)^2(1-x)=1+x-x^2-x^3\ge 1$, $b\le 1+x$. Consequently $b(M+1)\le(1+x)((1-x)N-2)\le N-2$. The centered scaled subpatch $bD_M$ therefore fits inside $D_N$. Take $D=D_N$, $k=(2N+1)^2$, and $n=(2M+1)^2$ scaled hexagons in this subpatch. In particular the region $D$ is the union of precisely $k$ unscaled unit-area hexagons as required.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
