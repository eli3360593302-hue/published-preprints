# Exact one-dimensional objective bounds for terminal extrapolation

[Read the full proof](../../proof-notes/2026-12-01/open-systems/exact-one-dimensional-objective-bounds-for-terminal-extrapolation-c1aa655d-9d0.md)

**Independently checked answer**

## Original problem

For every integer N >= 1, L,D>0, constant stepsize h in (0,1], and extrapolation factor c >= 1, let f:R->R range over convex functions with L-Lipschitz derivative that attain a minimum at x_*, and let x_0 satisfy |x_0-x_*|<=D. Generate x_{k+1}=x_k-(h/L)f'(x_k) for k=0,...,N-1 and report x_sigma=x_0+c(x_N-x_0). Is the exact one-dimensional worst-case objective gap sup_f [f(x_sigma)-f(x_*)] equal to max{LD^2/(4Nhc+2), (LD^2/2)(1-c+c(1-h)^N)^2}, with the first value attained by the Huber function phi_{L,eta}(x)=Lx^2/2 for |x|<=eta and L eta |x|-L eta^2/2 for |x|>eta, using eta=D/(2Nhc+1), and the second attained by the quadratic f(x)=Lx^2/2?

[Section 5.2, Limitations of One-Dimensional Worst-Case Functions](https://arxiv.org/abs/2402.12493v4)

## Result

For the first term take the Huber function of source Eq. (2.3) with radius $\eta=D/(2cH+1)$ and start at $x_0=D$. The proposed iterates
$$
x_i=D-\eta\sum_{j<i}h_j
$$
and their report $y=D-cH\eta=(1+cH)\eta$ are all at least $\eta$. Thus every update uses the actual derivative $L\eta$, and $f(y)=L\eta y-L\eta^2/2=LD^2/(4cH+2)$. For the other term $f(x)=Lx^2/2$ from $x_0=D$ gives $x_N=RD$, hence $y=BD$ and objective gap $LD^2B^2/2$. This proves both directions. If the epigraph model imposes exactly rank one, both witnesses have $x_0-x_\star=D>0$; the upper bound covers them and every feasible scalar problem.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
