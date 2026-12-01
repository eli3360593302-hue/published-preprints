# Villuendas–Besançon–Malick, Conjecture 2

[Read the full proof](../../proof-notes/2026-12-01/open-systems/villuendas-besan-on-malick-conjecture-2-f801b7ed-1bd.md)

**Independently checked answer**

## Original problem

For every integer m >= 2, consider the linear program obtained by relaxing x in {0,1}^{2m} to x in [0,1]^{2m} in the problem min 1^T x subject to (2m+1)(x_1+x_{2m}) + sum_{k=2}^{2m-1} x_k >= 4m+2 and, for every i,j in {1,...,2m} with j-i>2, floor((j-i-1)/2)(x_i+x_j-1) <= sum_{k=i+1}^{j-1}x_k. Prove or disprove that this LP has an optimal solution x_m^circ for which there are i,j in {1,...,2m} with j-i>2 such that floor((j-i-1)/2)(x_m^circ)_i(x_m^circ)_j > sum_{k=i+1}^{j-1}(x_m^circ)_k; equivalently in the stated construction, the matrix X=x_m^circ(x_m^circ)^T+Diag(x_m^circ-(x_m^circ)^2), where Diag places its vector argument on the diagonal, violates the corresponding quadratic compactness constraint and is therefore infeasible for the naive semidefinite relaxation.

[Appendix B, Non-ROAD instances](https://arxiv.org/abs/2504.17543v2)

## Result

In the prescribed lift $X=xx^\top+\mathrm{Diag}(x-x^2)$ we have $X_{ii}=x_i$, $X_{ij}=x_ix_j$ for $i\ne j$. The naive SDP compactness row for $i=1,j=2m$ is violated by exactly

$$
(m-1)(\alpha^2-(2\alpha-1))=(m-1)(1-\alpha)^2>0.
$$

The box-derived Schur constraint indeed holds, with covariance $\mathrm{Diag}(x-x^2)\succeq0$, so the failure occurs at the intended row. Since $2m-1>2$ for all $m\ge2$, this proves the quantified claim in Conjecture 2 including the smallest case.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
