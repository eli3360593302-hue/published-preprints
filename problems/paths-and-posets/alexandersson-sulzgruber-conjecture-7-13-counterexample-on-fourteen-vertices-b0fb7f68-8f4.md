# Alexandersson–Sulzgruber Conjecture 7.13 · counterexample on fourteen vertices

[Read the full proof](../../proof-notes/2026-12-01/paths-and-posets/alexandersson-sulzgruber-conjecture-7-13-counterexample-on-fourteen-vertices-b0fb7f68-8f4.md)

**Independently checked answer**

## Original problem

For every finite oriented graph G without loops or multiple edges and every composition alpha of its vertex count, in the expansion omega G_G(x;q+1) = sum_alpha c^G_alpha(q) Psi_alpha(x)/z_alpha, the nonnegative integer coefficient sequence of c^G_alpha(q) is unimodal.

No oriented parallel/antiparallel edges. Use all colorings, ascent exponent in the original directed graph, the substitution q+1 before expansion, the original QSym omega, normalized type-I Psi. S empty. Graphs need not be Dyck, unit interval, or acyclic. Zero coefficient allowed.

[Conjecture 7.13, p.10891 journal, page 34 arXiv PDF; Definition 7.9, Theorem 7.10, eq. (28) caution; differs from chromatic function unimodality and the S-forced vertical-strip problem.](https://arxiv.org/pdf/1807.02460v2#page=34)

## Result

Alexandersson–Sulzgruber Conjecture 7.13 · counterexample on fourteen vertices.

Conjecture 7.13 of [Alexandersson–Sulzgruber, IMRN 2021 (14), 10848–10907](https://doi.org/10.1093/imrn/rnz130), as in [arXiv:1807.02460v2, p.34](https://arxiv.org/pdf/1807.02460v2#page=34), is false. There is an oriented forest with no loops or multiple edges for which the original coefficient $c^G_{\alpha}(q)$ of $\Psi_\alpha/z_\alpha$ in $\omega G_G(\mathbf x;q+1)$ is

$$
2880q^5\big((1+q)^4+4\big),\qquad \alpha=(2,1,1,1,1,2,2,2,2).
$$

Its coefficients at degrees $5,6,7$ are $14400,11520,17280$. The decrease and subsequent increase violate unimodality.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
