# Uniform transient bound for a symmetric vehicle string

[Read the full proof](../../proof-notes/2026-12-01/open-systems/uniform-transient-bound-for-a-symmetric-vehicle-string-0f1afbc1-a5e.md)

**Independently checked answer**

## Original problem

For every integer n >= 3, consider the homogeneous initial-condition dynamics xi_dot=A_n xi with xi=(x,dot{x}) in R^(2n), A_n=[[0,I_n],[-L_n,-L_n-0.1I_n]], where L_n is the symmetric path Laplacian with diagonal entries 1,2,...,2,1 and adjacent off-diagonal entries -1. (This is the double-integrator vehicle string with beta_p=beta_d=0, after translating positions to set the desired spacing d=0.) Let y=C_n x in R^3, where C_n x=(x_1-x_2, x_floor(n/2)-x_(floor(n/2)+1), x_(n-1)-x_n)^T. Does there exist a constant M<infinity, independent of n, such that for every n >= 3, every initial state xi_0 in R^(2n), and every t >= 0, ||C_n e^(tA_n) xi_0||_infinity <= M||xi_0||_infinity; equivalently, is sup_(n>=3) sup_(t>=0) ||[C_n,0]e^(tA_n)||_infinity finite?

[Section IV.B, Bidirectional (symmetric) vehicle string](https://arxiv.org/abs/2210.08903v1)

## Result

For the symmetric string and the three outputs of Hansson–Tegling §IV.B, arbitrary initial positions and velocities give a size-independent induced $\ell_\infty$ transient bound, uniform over all $t\ge0$. The same proof covers all adjacent gaps and gives their size-uniform $O((1+t)^{-1/2})$ envelope. The middle-gap envelope is sharp in the joint supremum over string lengths.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
