# Irreducible Gaussian CLTs at every intermediate combinatorial dimension

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/irreducible-gaussian-clts-at-every-intermediate-combinatorial-dimension-9901c5f4-c5d.md)

**Independently checked answer**

## Original problem

For every integer d≥3 and real α∈(1,d), construct a sequence of order-d Gaussian homogeneous sums with coefficients 1 and combinatorial dimension α whose normalized law obeys an irreducible CLT.

X_v i.i.d. standard Gaussians, |V_n|→∞, symmetric diagonal-free d-tuple supports E_n. Dimension requires |E_n|≥c'|V_n|^α and |E_n∩ΠA_i|≤c max_i|A_i|^α uniformly over rectangles. Irreducibility is Def. 2.1 disjoint-box approximation prohibition.

[Caravenna–Cottini–Peccati 2510.00748v2 Q2, Definitions 2.1 and 2.8, Eqs. (2.4), (2.6)](https://arxiv.org/abs/2510.00748v2)

## Result

Every $T_n$ lies in the $d$-th Gaussian Wiener chaos for the isonormal process over $\ell^2(\mathbb N)$ with $G_i$ on the coordinate basis: each monomial is a product of distinct first Hermite polynomials of independent coordinates. The [Nualart–Peccati fourth moment theorem, Ann. Probab. 33 (2005), Theorem 1](https://doi.org/10.1214/009117904000000621) applies at fixed $d$, since the variances are one and the fourth moments converge to 3. It gives $T_n\Rightarrow N(0,1)$. In the original ordered convention $Z_n=d!\sum_{e\in H_n}Y_e$, $|E_n|=d!M_n$, and $Z_n/\sqrt{d!|E_n|}=T_n$. The source's Theorem 2.11(a) applies to the symmetric, non-diagonal supports of dimension $\alpha>1$ and gives irreducibility in Definition 2.1. Thus we have the normalized irreducible Gaussian CLT with every specified $d,\alpha$, using the same supports throughout.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
