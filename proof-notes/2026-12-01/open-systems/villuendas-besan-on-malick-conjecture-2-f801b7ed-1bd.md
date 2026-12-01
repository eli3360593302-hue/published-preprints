# Villuendas–Besançon–Malick, Conjecture 2

[Research question card](../../../problems/open-systems/villuendas-besan-on-malick-conjecture-2-f801b7ed-1bd.md)

## Original problem

For every integer m >= 2, consider the linear program obtained by relaxing x in {0,1}^{2m} to x in [0,1]^{2m} in the problem min 1^T x subject to (2m+1)(x_1+x_{2m}) + sum_{k=2}^{2m-1} x_k >= 4m+2 and, for every i,j in {1,...,2m} with j-i>2, floor((j-i-1)/2)(x_i+x_j-1) <= sum_{k=i+1}^{j-1}x_k. Prove or disprove that this LP has an optimal solution x_m^circ for which there are i,j in {1,...,2m} with j-i>2 such that floor((j-i-1)/2)(x_m^circ)_i(x_m^circ)_j > sum_{k=i+1}^{j-1}(x_m^circ)_k; equivalently in the stated construction, the matrix X=x_m^circ(x_m^circ)^T+Diag(x_m^circ-(x_m^circ)^2), where Diag places its vector argument on the diagonal, violates the corresponding quadratic compactness constraint and is therefore infeasible for the naive semidefinite relaxation.

[Appendix B, Non-ROAD instances](https://arxiv.org/abs/2504.17543v2)

## Result

In the prescribed lift $X=xx^\top+\mathrm{Diag}(x-x^2)$ we have $X_{ii}=x_i$, $X_{ij}=x_ix_j$ for $i\ne j$. The naive SDP compactness row for $i=1,j=2m$ is violated by exactly

$$
(m-1)(\alpha^2-(2\alpha-1))=(m-1)(1-\alpha)^2>0.
$$

The box-derived Schur constraint indeed holds, with covariance $\mathrm{Diag}(x-x^2)\succeq0$, so the failure occurs at the intended row. Since $2m-1>2$ for all $m\ge2$, this proves the quantified claim in Conjecture 2 including the smallest case.

## Proof and verification

Source: [arXiv:2504.17543v2, Appendix B, PDF pp. 22–23](https://arxiv.org/pdf/2504.17543v2#page=22), with the definition of ROAD on p. 8. The result holds for every integer \(m\ge2\), the exact unit costs and weights in \((\mathrm{CE})_m\), and the naive SDP in the paper.

## The complete LP certificate

Write \(s=x_1+x_{2m}\), \(T=\sum_{i=2}^{2m-1}x_i\), and \(Z=s+T\). Two legal primal constraints give
\[
(2m+1)s+T\ge4m+2,\qquad T-(m-1)s\ge-(m-1).
\]
Multiplying them respectively by \(1/3\) and \(2/3\) and adding gives \(Z\ge(2m+4)/3\). Equality forces
\[
s=\frac{5m+1}{3m},\qquad T=(m-1)(s-1).
\]
Put \(\alpha=s/2\) and \(t=(s-1)/2=(2m+1)/(6m)\). The vector \(x_1=x_{2m}=\alpha,\ x_i=t\) for \(2\le i<2m\) realizes equality in both constraints. Here \(0<t<1/2\) and \(0<\alpha<1\).

For every constrained pair different from the full endpoint pair put \(L=j-i-1\); all between the chosen pair are interior positions, with sum \(Lt\). With both ends interior the linear left side is nonpositive. With one end original its endpoint score is at most \(t\), because that endpoint is \(\le1\); multiplication by \(\lfloor L/2\rfloor\le L\) preserves feasibility. The full endpoint pair has linear equality. All box and knapsack constraints therefore hold, so the vector is an LP optimum.

In the prescribed lift \(X=xx^\top+\mathrm{Diag}(x-x^2)\) we have \(X_{ii}=x_i\), \(X_{ij}=x_ix_j\) for \(i\ne j\). The naive SDP compactness row for \(i=1,j=2m\) is violated by exactly
\[
(m-1)(\alpha^2-(2\alpha-1))=(m-1)(1-\alpha)^2>0.
\]
The box-derived Schur constraint indeed holds, with covariance \(\mathrm{Diag}(x-x^2)\succeq0\), so the failure occurs at the intended row. Since \(2m-1>2\) for all \(m\ge2\), this proves the quantified claim in Conjecture 2 including the smallest case.

## The quantifier in the consequent about ROAD

There is also an LP optimum whose naive rank-one adjusted lift **is** feasible. Take \(x_1=1,\ x_{2m}=s-1,\ x_i=t\) on the interior. The same LP certificate and pair checks apply. The full endpoint quadratic row is now equality, because the endpoint product is \(s-1\). Every other endpoint product is at most \(t\), so \(\lfloor L/2\rfloor t\le Lt\) proves every other quadratic row. Again the Schur and knapsack constraints hold.

Thus for every \(m\) both feasible and infeasible lifts occur among optimal LP solutions. If the following ROAD sentence in Conjecture 2 means that all optimum choices lift feasibly, the failed symmetric choice refutes that universal property. If ROAD requires only existence of a feasible optimal lift, all the instances do have it, by the asymmetric choice. These two facts settle the distinction without silently substituting one meaning for the other.

The paper already exhibits one \(m=5\) point and computations for \(2\le m\le800\). Its author publication list still points to this preprint. By 2026-12-01 exact-ID and title search across follow-ons, author page and GitHub/Lean did not yield a proof for every \(m\). MathDB's summary says "disproves" without giving a reference or proof and simultaneously reproduces the quantified conjecture; it does not substantiate an external exact result. See [author publication list](https://hubertvilluendas.github.io/cv/).
