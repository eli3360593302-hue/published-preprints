# First nonzero coefficients of the normalized Schläfli–Gessel–Seo Hankel minors

**Partial progress**

## Original problem

Every Hankel minor of (P_{n+1,1}(a,b)/n!) is coefficientwise nonnegative jointly in a,b.

P_0(x;a,b)=1, P_n=x∏_{j=1}^{n−1}(x+ja+(n−j)b) for n≥1; P_{n,k}=[x^k]P_n.

[Sokal 2105.05583v2 and Monatshefte Math. 200 §6 Conjecture 6.2a](https://link.springer.com/article/10.1007/s00605-022-01687-0)

## Result

Perform simultaneous consecutive row differences, leaving row zero unchanged, and then simultaneous consecutive column differences, leaving column zero unchanged. These are multiplications by unit triangular matrices with immediately adjacent difference entries; the determinant is preserved. The top left entry is $1+O(b)$ and every other entry is divisible by $b$. For a permutation using the top left entry, there are at least $r-1$ factors of $b$; if it does not use this entry there are at least $r$. The coefficient of $b^{r-1}$ is therefore the determinant of the coefficients of $b$ in the lower right $(r-1)$-block. Those coefficients are

$$
S_{\alpha_i+\beta_j}-S_{\alpha_{i-1}+\beta_j}
-S_{\alpha_i+\beta_{j-1}}+S_{\alpha_{i-1}+\beta_{j-1}}
=\sum_{u\in I_i,\,v\in J_j}\Delta^2 S_{u+v}.
$$

This identifies the matrix in (1) without any constraint on the gaps. Expand its determinant by multilinearity first in rows, then in columns, to get a sum of Cauchy determinants with one $u_i\in I_i$ and one $v_j\in J_j$ for each row and column. The intervals are nonempty, disjoint and ordered. For each choice, the Cauchy determinant is the positive rational number

$$
\det[(u_i+v_j+2)^{-1}]
=\frac{\prod_{i<i'}(u_{i'}-u_i)\prod_{j<j'}(v_{j'}-v_j)}
{\prod_{i,j}(u_i+v_j+2)}.
\tag{2}
$$

Every summand is positive and there is at least one summand. This proves (1). When both sets of indices are consecutive, there is exactly one Cauchy determinant and (2) is a single product formula.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
