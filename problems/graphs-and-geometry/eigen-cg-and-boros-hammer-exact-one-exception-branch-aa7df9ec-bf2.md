# Eigen-CG and Boros–Hammer: exact one-exception branch

**Partial progress**

## Original problem

Fix any integer n >= 1. For every (v_0,v) in R x R^n, let E-CG(v_0,v) denote the inequality in variables x in R^n and X=(X_ij)_{1 <= i < j <= n}, sum_{1 <= i < j <= n} ceil(2v_i v_j) X_ij + sum_{i=1}^n ceil(v_i^2+2v_i v_0)x_i + floor(v_0^2) >= 0. A Boros--Hammer inequality is, for any (w_0,w) in Z x Z^n, sum_{1 <= i < j <= n} 2w_iw_j X_ij + sum_{i=1}^n w_i(w_i+2w_0-1)x_i + w_0(w_0-1) >= 0. Is every E-CG(v_0,v) implied by a nonnegative linear combination of Boros--Hammer inequalities? This would extend the proved result for the restricted F_2 Eigen-CG family to all real (v_0,v), and would show that the full Eigen-CG and BH families have the same conic closure.

[Section 3.2, Closure comparison of restricted families](https://arxiv.org/abs/2604.00932v1)

## Result

Choose K_0 and K_1 independently. For each of the at most four pairs, $K(Z)=K_0+(K_1-K_0)Z$ is integer affine. Thus $(Y-K(Z))(Y-K(Z)-1)$, reduced using the Boolean monomials, is one original BH inequality. The two remainders give $f_0(j_0)(1-Z)+f_1(j_1)Z$, a nonnegative combination of the BH bounds $1-Z$ and Z. This proves polynomial equality in the original lifted coordinates, with no auxiliary moment or extended variable. As an example outside F₂, $p^2=3,\;a=t=1/3$ gives $v_0=v_j=1/\sqrt3$ and any other $v_i=\sqrt3\, w_i$. It meets the exact integer-coefficient conditions while $v_j^2=1/3$.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
