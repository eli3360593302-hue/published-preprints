# A rational obstruction to three-step unit conjugate-gradient termination

[Research question card](../../../problems/open-systems/a-rational-obstruction-to-three-step-unit-conjugate-gradient-termination-3acfafb3-008.md)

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

## Proof and verification

**Scope.** The initial exact Cauchy step and the two subsequent unit steps in Liu–Ni–Liu–Sun's comparison in Remark 3. One rational positive-definite two-dimensional quadratic defeats all choices of both real momentum coefficients, including choices depending on the entire quadratic and its minimizer.

## Source and contract

[Liu–Ni–Liu–Sun, arXiv:2303.13345v1, §2 Remark 3](https://arxiv.org/html/2303.13345v1#S2), contrast Theorem 2.1's three-step result for gradient-scaled subspace CG with the ordinary recurrence (1.2). Ordinary CG with exact first Cauchy step and then fixed unit step sizes chooses \(d_k=-g_k+\beta_k d_{k-1}\) for \(k=1,2\). The question is whether every positive-definite two-dimensional quadratic and every start can terminate at some \(j\in\{0,1,2,3\}\), even with arbitrary real \(\beta_1,\beta_2\). A convention incorporating the nonzero initial Cauchy scalar into \(d_0\) merely rescales the freely chosen \(\beta_1\).

## Counterexample

Use \(f(x)=\frac12 x^\top A x\), with minimum at \(0\), and
\[
A=\begin{pmatrix}2&1/2\\1/2&1/2\end{pmatrix},\qquad
x_0=(2/3,-2/3)^\top.
\]
The matrix is positive definite because its first principal minor is \(2\) and its determinant is \(3/4\). The initial gradient is \(g_0=(1,0)^\top\). With \(d_0=-g_0\), exact minimization along the half-ray gives \(\alpha_0=g_0^\top g_0/(g_0^\top A g_0)=1/2>0\), so
\[
x_1=(1/6,-2/3)^\top,\qquad g_1=(0,-1/4)^\top.
\]
Writing \(b=-\beta_1\), the next direction and iterate are
\[
d_1=(b,1/4)^\top,\qquad x_2=(1/6+b,-5/12)^\top.
\]
The displayed \(x_0,x_1,x_2\) are nonzero for all \(b\). The last trial is \(x_3=(I-A)x_2+\beta_2d_1\), and
\[
(I-A)x_2=(1/24-b,\,-7/24-b/2)^\top.
\]
The determinant of \(d_1\) and this trial's first summand is
\[
-\frac12 b^2-\frac1{24}b-\frac1{96}
=-\frac12\left((b+1/24)^2+\frac{11}{576}\right)<0.
\]
This determinant is unchanged on adding \(\beta_2d_1\), so \(x_3\ne0\) for every pair of reals. Invertibility gives \(g_j\ne0\) at all four indices. The expression is an exact certificate on the full coefficient space, and does not rely on conjugacy constraints, a named choice of momentum, a descent constraint, or numerical termination.

The general comparison at this horizon reduces to whether the determinant of \(d_1=-g_1+\beta_1d_0\) and \((I-A)(x_1+d_1-x^*)\) vanishes. If the exact Cauchy step did not already terminate in two dimensions, \(g_1\ne0\) and \(g_1\perp d_0\), so \(d_1\ne0\) for every \(\beta_1\). Any parameter root of the determinant is sufficient for some real \(\beta_2\) to make \(x_3=x^*\), and a successful \(x_2=x^*\) itself gives a root. Thus the strict discriminant inequality of this example also persists on an open neighborhood of data with nonzero initial and first gradients.

## Published comparison and priority

The [JOTA 2024 article](https://link.springer.com/article/10.1007/s10957-023-02325-x) is the journal version. In a [publicly visible copy of the published text](https://www.researchgate.net/publication/376175912_A_New_Subspace_Minimization_Conjugate_Gradient_Method_for_Unconstrained_Minimization), Remark 3 changes the preprint's tentative wording to a categorical impossibility assertion, and follows it with a numerical comparison to Fletcher–Reeves on a different diagonal example. That comparison does not quantify over arbitrary \(\beta_1,\beta_2\) and the remark does not provide a proof of the general impossibility. The original preprint post-Cauchy unit-step reading is answered here, with credit for the later stated conclusion retained. Ordinary exact-line-search finite termination changes a step in the counterexample's contract. Targeted checking by article title, DOI, theorem/remark, forward CG papers, and GitHub/Lean did not locate a proof of the arbitrary-coefficient obstruction. This is a bounded literature check.
