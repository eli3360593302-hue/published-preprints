# A rational obstruction to three-step unit conjugate-gradient termination

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-rational-obstruction-to-three-step-unit-conjugate-gradient-termination-3acfafb3-008.md)

**Independently checked answer**

## Original problem

For every symmetric positive definite A∈R^{2×2}, every b∈R², and every initial point x_0∈R², consider minimizing q(x)=½xᵀAx+bᵀx, and write g_k=Ax_k+b. If g_0≠0, take d_0=−g_0 and the exact Cauchy step x_1=x_0+α_0d_0, where α_0 minimizes q(x_0+αd_0) over α>0. A subspace minimization conjugate-gradient scheme allowing directions u_kg_k+v_k(x_k−x_{k−1}), with real coefficients u_k,v_k and its scaling parameter fixed at one, is known to achieve g_j=0 for some integer j∈{0,1,2,3} using unit steps after this initial step. Can a traditional conjugate-gradient method, with a rule choosing real coefficients β_k and updates d_k=−g_k+β_kd_{k−1}, x_{k+1}=x_k+d_k for every k≥1 before termination, guarantee the same g_j=0 conclusion for all such A,b,x_0 without any further line search, or is this guarantee impossible?

[Section 2.1, Remark 3](https://arxiv.org/abs/2303.13345v1)

## Result

Use $f(x)=\frac12 x^\top A x$, with minimum at $0$, and

$$
A=\begin{pmatrix}2&1/2\\1/2&1/2\end{pmatrix},\qquad
x_0=(2/3,-2/3)^\top.
$$

The matrix is positive definite because its first principal minor is $2$ and its determinant is $3/4$. The initial gradient is $g_0=(1,0)^\top$. With $d_0=-g_0$, exact minimization along the half-ray gives $\alpha_0=g_0^\top g_0/(g_0^\top A g_0)=1/2>0$, so

$$
x_1=(1/6,-2/3)^\top,\qquad g_1=(0,-1/4)^\top.
$$

Writing $b=-\beta_1$, the next direction and iterate are

$$
d_1=(b,1/4)^\top,\qquad x_2=(1/6+b,-5/12)^\top.
$$

The displayed $x_0,x_1,x_2$ are nonzero for all $b$. The last trial is $x_3=(I-A)x_2+\beta_2d_1$, and

$$
(I-A)x_2=(1/24-b,\,-7/24-b/2)^\top.
$$

The determinant of $d_1$ and this trial's first summand is

$$
-\frac12 b^2-\frac1{24}b-\frac1{96}
=-\frac12\left((b+1/24)^2+\frac{11}{576}\right)<0.
$$

This determinant is unchanged on adding $\beta_2d_1$, so $x_3\ne0$ for every pair of reals. Invertibility gives $g_j\ne0$ at all four indices. The expression is an exact certificate on the full coefficient space, and does not rely on conjugacy constraints, a named choice of momentum, a descent constraint, or numerical termination.

The initial exact Cauchy step and the two subsequent unit steps in Liu–Ni–Liu–Sun's comparison in Remark 3. One rational positive-definite two-dimensional quadratic defeats all choices of both real momentum coefficients, including choices depending on the entire quadratic and its minimizer.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
