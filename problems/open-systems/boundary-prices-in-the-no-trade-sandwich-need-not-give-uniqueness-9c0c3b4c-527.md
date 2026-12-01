# Boundary prices in the no-trade sandwich need not give uniqueness

**Correction to a public claim**

## Original problem

In the n-asset CFMM problem of maximizing U(x-y) over x,y in R_+^n subject to phi(R+Gamma y-x)=phi(R), R+Gamma y-x>=0, and R>=x>=0, where R>0, Gamma=diag(gamma_i) with 0<gamma_i<1 for every i, U and phi are continuously differentiable, U is pseudoconcave with grad U(z)>=0 for every z in R^n, and phi:R_+^n->R is quasilinear (all its sublevel and upper-level sets are convex) with grad phi(z) componentwise nonnegative and nonzero for every z>0, do quasilinear trade functions that are neither convex nor concave have the same no-arbitrage robustness as the convex arithmetic and geometric trade functions—namely, is (x,y)=(0,0) the unique utility-maximizing trade exactly when there exists alpha>=0 such that alpha Gamma grad phi(R)<=grad U(0)<=alpha grad phi(R), componentwise?

[Section 6](https://arxiv.org/abs/2405.06854)

## Result

Let $R=(1,2)$, $\Gamma=\frac12 I$, and

$$
\phi(z)=\frac{z_1+1+\sqrt{(z_1+1)^2+4(z_2+1)}}2,\qquad
U(w)=3w_1+\frac12 w_2.
$$

Write $s=z_1+1$, $v=z_2+1$, $D=\sqrt{s^2+4v}$. The number $\phi(z)>0$ is the positive root of $T^2-sT-v=0$; the other root is negative. For any $c>0$,

$$
\phi(z)\ge c \iff cs+v\ge c^2,\quad
\phi(z)\le c \iff cs+v\le c^2.
$$

Both level sets are therefore half-spaces intersected with the orthant. Levels $c\le0$ are trivial. The function is smooth on a neighborhood of the whole orthant and $\partial_1\phi=\phi/D>0$, $\partial_2\phi=1/D>0$. Its second derivatives $\partial_{11}\phi=2v/D^3>0$, $\partial_{22}\phi=-2/D^3<0$ rule out both convexity and concavity. The normals $(c,1)$ vary with level $c$, so the invariant is also not a reparameterized affine sum. $U$ is smooth, pseudoconcave and strictly increasing in the componentwise sense.

, Escudero–Lara–Sama, arXiv:2405.06854v1, problem (Q), assumptions (3.1)–(3.2), Definition 4.1 and Theorem 4.1, with genuine quasilinear, neither convex nor concave invariants as suggested in §6. The weak sandwich characterizes that zero is an optimum; it does not characterize unique optimality. The counterexample below has strictly positive price coordinates, strictly increasing linear utility, strictly positive resulting reserves, and complementary baskets. The feasible set is compact.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
