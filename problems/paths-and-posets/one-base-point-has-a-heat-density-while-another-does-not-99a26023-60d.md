# One base point has a heat density while another does not

[Read the full proof](../../proof-notes/2026-12-01/paths-and-posets/one-base-point-has-a-heat-density-while-another-does-not-99a26023-60d.md)

**Independently checked answer**

## Original problem

Does there exist a complete Riemannian manifold (M,g) with μ(M)=+∞ that does not have the L∞-Liouville property (that is, M admits a nonconstant bounded harmonic function), a measurable set E⊂M, and distinct points p,q∈M such that, for any R>0, the limit θ_E(p):=lim_{s→0+} ∫_{E\B_R(p)} K_s(x,p)dμ(x) exists, whereas θ_E(q):=lim_{s→0+} ∫_{E\B_R(q)} K_s(x,q)dμ(x) does not exist, where K_s(x,y):=|Γ(-s/2)|^{-1}∫_0^∞H_M(x,y,t)t^{-1-s/2}dt and H_M is the minimal heat kernel of (M,g)? This would contrast with the proved L∞-Liouville case, in which existence at one point forces existence at every point with the same value.

Source proves: under the L^infty-Liouville property, existence at one point implies existence everywhere with the same value.

[Appendix 7.1 'On the existence/nonexistence of theta_E at different points' (also Section 5.2)](https://arxiv.org/abs/2306.11590v5)

## Result

This answers the existence question of [Michele Caselli and Luca Gennaioli, arXiv:2306.11590v5, Lemma 5.3 and §7.1](https://arxiv.org/html/2306.11590v5#S7.SS1), There is a connected, geodesically and stochastically complete smooth surface of infinite volume, a single Borel set $E$, and distinct points $p,q$ on it such that for every fixed $R>0$, the original cutoff heat density tends to $1/2$ at $p$, while at $q$ it has subsequences tending to $1/4$ and $3/4$. The surface has nonconstant bounded harmonic functions. In fact the limit is $1/2$ at the entire central circle and fails at every other point.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
