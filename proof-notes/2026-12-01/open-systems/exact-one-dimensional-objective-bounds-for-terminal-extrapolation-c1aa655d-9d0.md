# Exact one-dimensional objective bounds for terminal extrapolation

[Research question card](../../../problems/open-systems/exact-one-dimensional-objective-bounds-for-terminal-extrapolation-c1aa655d-9d0.md)

## Original problem

For every integer N >= 1, L,D>0, constant stepsize h in (0,1], and extrapolation factor c >= 1, let f:R->R range over convex functions with L-Lipschitz derivative that attain a minimum at x_*, and let x_0 satisfy |x_0-x_*|<=D. Generate x_{k+1}=x_k-(h/L)f'(x_k) for k=0,...,N-1 and report x_sigma=x_0+c(x_N-x_0). Is the exact one-dimensional worst-case objective gap sup_f [f(x_sigma)-f(x_*)] equal to max{LD^2/(4Nhc+2), (LD^2/2)(1-c+c(1-h)^N)^2}, with the first value attained by the Huber function phi_{L,eta}(x)=Lx^2/2 for |x|<=eta and L eta |x|-L eta^2/2 for |x|>eta, using eta=D/(2Nhc+1), and the second attained by the quadratic f(x)=Lx^2/2?

[Section 5.2, Limitations of One-Dimensional Worst-Case Functions](https://arxiv.org/abs/2402.12493v4)

## Result

For the first term take the Huber function of source Eq. (2.3) with radius $\eta=D/(2cH+1)$ and start at $x_0=D$. The proposed iterates
$$
x_i=D-\eta\sum_{j<i}h_j
$$
and their report $y=D-cH\eta=(1+cH)\eta$ are all at least $\eta$. Thus every update uses the actual derivative $L\eta$, and $f(y)=L\eta y-L\eta^2/2=LD^2/(4cH+2)$. For the other term $f(x)=Lx^2/2$ from $x_0=D$ gives $x_N=RD$, hence $y=BD$ and objective gap $LD^2B^2/2$. This proves both directions. If the epigraph model imposes exactly rank one, both witnesses have $x_0-x_\star=D>0$; the upper bound covers them and every feasible scalar problem.

## Proof and verification

**Scope.** 任意一维可微凸函数，导数 \(L\)-Lipschitz，有最优点且初距至多 \(D\)。任意 \(N\ge1\)、\(h\in(0,1]\)、\(c\ge1\)，在原报告点 \(x_\sigma=x_0+c(x_N-x_0)\) 上取精确上确界。原目标式 (5.3) 全量词成立。下证亦容许每步任取 \(0\le h_i\le1\)。

## Source and statement

Alan Luner and Benjamin Grimmer, [On Averaging and Extrapolation for Gradient Descent, arXiv:2402.12493v4, §5.2](https://arxiv.org/html/2402.12493v4#S5.SS2), Eq. (5.3) and the paragraph describing the two curves in Fig. 7, numerically identify the Huber and quadratic curves for their objective-gap problem with the rank-one restriction. The question here is whether their maximum is exact for every parameter in that scalar problem. The broader Fig. 7 comparison to unconstrained-rank performance is a separate question.

For \(h_0,\dots,h_{N-1}\in[0,1]\), put
$$
H=\sum_{i=0}^{N-1}h_i,\qquad R=\prod_{i=0}^{N-1}(1-h_i),\qquad B=1-c+cR.
$$
For the iteration \(x_{i+1}=x_i-(h_i/L)f'(x_i)\), the exact worst objective gap at \(y=x_0+c(x_N-x_0)\) is
$$
\max\left\{\frac{LD^2}{4cH+2},\ \frac{LD^2}{2}B^2\right\}.
$$
For the original steps \(h_i=h\), this gives \(H=Nh\), \(R=(1-h)^N\). Both extremizing examples start at distance exactly \(D\), so the equality also applies with an exact-radius constraint.

## Upper bound

Translate a minimizing point to \(0\), subtract the minimal value, and reflect the coordinate if necessary so that \(0\le x_0\le D\). Let \(g=f'\). Convexity and \(L\)-smoothness give \(0\le g(x)\le Lx\) for \(x\ge0\), since \(g(0)=0\). Therefore
$$
(1-h_i)x_i\le x_{i+1}\le x_i,\qquad
Rx_0\le x_N\le x_i\quad(0\le i\le N).
$$
As \(c\ge1\), \(y\le x_N\), and also \(y\ge Bx_0\).

If \(y\ge0\), every update is taken at \(x_i\ge y\). Writing \(s=g(y)\ge0\), the decreasing trajectory and monotone derivative give
$$
y=x_0-\frac{c}{L}\sum_{i=0}^{N-1}h_i g(x_i)
\le D-\frac{cH}{L}s.
$$
On \([0,y]\), \(g(u)\le\min(Lu,s)\) and \(s/L\le y\). Consequently
$$
f(y)-f(0)
=\int_0^y g(u)\,du
\le sy-\frac{s^2}{2L}
\le Ds-\frac{2cH+1}{2L}s^2
\le \frac{LD^2}{4cH+2}.
$$

If \(y<0\), \(y\ge Bx_0\) forces \(B<0\) and \(|y|\le(-B)D\). By smoothness and \(g(0)=0\),
$$
f(y)-f(0)\le \frac{L}{2}y^2\le \frac{LD^2}{2}B^2.
$$
These two cases include a trajectory that reaches the minimizing point and functions with multiple minimizers. The bounds require no second derivatives.

## Exact attainment

For the first term take the Huber function of source Eq. (2.3) with radius \(\eta=D/(2cH+1)\) and start at \(x_0=D\). The proposed iterates
$$
x_i=D-\eta\sum_{j<i}h_j
$$
and their report \(y=D-cH\eta=(1+cH)\eta\) are all at least \(\eta\). Thus every update uses the actual derivative \(L\eta\), and \(f(y)=L\eta y-L\eta^2/2=LD^2/(4cH+2)\). For the other term \(f(x)=Lx^2/2\) from \(x_0=D\) gives \(x_N=RD\), hence \(y=BD\) and objective gap \(LD^2B^2/2\). This proves both directions. If the epigraph model imposes exactly rank one, both witnesses have \(x_0-x_\star=D>0\); the upper bound covers them and every feasible scalar problem.

For \(h=1\), the decreasing Huber curve and increasing quadratic curve meet at \(c=1+b\), where \((b+1)(2Nb^2+b-1)=0\). The positive root gives the factor and value stated just after Fig. 7. The proof uses the precise monotonicity \(x_i\ge y\) only on the side on which the algorithm was launched. On the overshoot side the quadratic controls the actual report independently.

## Prior work check

The [journal version, DOI 10.1287/moor.2024.0449](https://optimization-online.org/wp-content/uploads/2024/02/On_Averaging_and_Extrapolation_for_Gradient_Descent.pdf#page=23) retains the numerical statement. The authors' Theorem 4.1 gives the sharp unrestricted upper bound on its stated smaller interval of \(c\) and supplies a Huber witness. The present result pays the arbitrary-\(c\) rank-one upper bound. The [2026 localrings formal proof](https://github.com/localrings/gradient-descent-terminal-extrapolation) concerns the unrestricted-dimensional gradient critical scale of §5.1. The [epicycloids dimension-gap results](https://github.com/epicycloids/gradient-descent-dimension-gaps) concern the terminal objective for prescribed update schedules. The checked scopes supply neither the stated two-branch rank-one objective upper bound across all extrapolation factors nor the argument above.
