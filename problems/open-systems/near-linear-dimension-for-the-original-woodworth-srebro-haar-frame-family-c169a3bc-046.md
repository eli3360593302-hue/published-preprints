# Near-linear dimension for the original Woodworth–Srebro Haar-frame family

[Read the full proof](../../proof-notes/2026-12-01/open-systems/near-linear-dimension-for-the-original-woodworth-srebro-haar-frame-family-c169a3bc-046.md)

**Independently checked answer**

## Original problem

For every L,B > 0 and epsilon in (0,LB/2), consider minimizing an arbitrary convex function f on {x in R^d: ||x|| <= B} that is L-Lipschitz in the Euclidean norm, using a randomized first-order algorithm whose queries may leave the span of earlier oracle responses and whose oracle returns f(x) and an arbitrary subgradient in partial f(x). The paper's explicit construction proves that, when d >= (2L^8B^8/epsilon^8) log(L^4B^4/epsilon^4), some such f and a valid first-order oracle force expected Omega(L^2B^2/epsilon^2) oracle queries before an epsilon-suboptimal point is found; the corresponding deterministic lower bound needs only d = Theta(L^2B^2/epsilon^2). Can a more careful analysis of the randomized construction reduce this extra polynomial dimension requirement while preserving the same Omega(L^2B^2/epsilon^2) expected-query lower bound?

[Section 1, Introduction](https://arxiv.org/abs/1709.03594v2)

## Result

Normalize $L=B=1$ until the end. Fix a target $0<\alpha\le1/8$, set $k=\lfloor1/(4\alpha^2)\rfloor\ge16$ and $c=\alpha/k$, and draw $v=(v_1,\dots,v_k)$ as a uniform ordered orthonormal frame in $\mathbb R^d$. Set

$$
F_v(x)=\max_{j\le k}(\langle x,v_j\rangle-jc).
$$

It is a globally convex 1-Lipschitz function. At any query, return its exact value and $v_i$ with $i$ the least maximizing index, exactly the original oracle. This is a stateless valid subgradient selection for every $v$ and every query.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
