# The spectral hierarchy on the real sphere has a sharp first-order worst-case rate

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-spectral-hierarchy-on-the-real-sphere-has-a-sharp-first-order-worst-case-rate-73bac588-79e.md)

**Independently checked answer**

## Original problem

Let n,d be positive integers, let p be a homogeneous real polynomial of degree 2d in n variables, and let p_min=min{p(x): x in R^n, ||x||_2=1}. Let Q(p) and M=MaxSym((x_1^2+...+x_n^2)^d) be the maximally symmetric tensor-indexed matrices representing p and (x_1^2+...+x_n^2)^d, respectively; for every integer r>=d, set Q_r(p)=Pi_r(Q(p) tensor I_n^(tensor(r-d)))Pi_r and M_r=Pi_r(M tensor I_n^(tensor(r-d)))Pi_r, where Pi_r is the orthogonal projection onto the symmetric subspace of (R^n)^(tensor r), and define spec_r(p)=max{nu in R: Q_r(p)-nu M_r is positive semidefinite}. The known general estimate gives p_min-spec_r(p)=O(1/r) as r tends to infinity, while the five-variable quartic obtained by viewing the Choi-Lam form x_1^2x_2^2+x_1^2x_3^2+x_2^2x_3^2+x_4^4-4x_1x_2x_3x_4 as independent of a fifth variable has p_min-spec_r(p)=Omega(1/r^2). Does there exist an exponent k with 1<k<=2 such that, for every fixed n,d and every such p, there is a constant C_{p,n,d}>0 for which p_min-spec_r(p)<=C_{p,n,d}/r^k for all integers r>=d?

[Section 5.3](https://arxiv.org/abs/2412.13191)

## Result

The original spectral hierarchy cannot have a universal exponent $k>1$, even with constant depending on the form. A single fixed binary quartic $p(x,y)=x^2y^2$ gives, for every integer $r\ge2$,

$$
p_{\min}-\mathrm{sp}_r(p)\ \ge\ \frac1{33r}.
$$

The known upper bound $O(r^{-1})$ for all fixed forms is therefore sharp in its exponent.

Evidence · Sharp result checked independently within the stated scope.

[Browse topics](../README.md)
