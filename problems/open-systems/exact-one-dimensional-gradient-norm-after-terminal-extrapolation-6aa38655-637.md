# Exact one-dimensional gradient norm after terminal extrapolation

**Independently checked answer**

## Original problem

Prove or disprove that the one-dimensional worst-case gradient norm at the simple extrapolation point is the larger of the Huber and centered quadratic gradient-norm branches for arbitrary N≥1, L,D>0, h∈(0,1], c≥1.

Scalar convex smooth f:R→R, L-Lipschitz derivative, a minimizing point x*, initial distance at most D, N fixed h/L updates, report y=x0+c(xN−x0).

[§5.2, next sentence after the quadratic objective curve, and Fig. 7; journal Fig. 4](https://arxiv.org/html/2402.12493v4#S5.SS2)

## Result

For the first branch take the Huber function of source Eq. (2.3) with **radius $\eta=D/(1+cH)$**, and start at $x_0=D$. The updates stay at $x_i=D-\eta\sum_{j<i}h_j\ge\eta$ since $c\ge1$; induction uses $f'(x_i)=L\eta$. Consequently $y=D-cH\eta=\eta$, where the smooth Huber join has derivative $L\eta$. For the second branch use $f(x)=Lx^2/2$ at $x_0=D$. Its iterates give $x_N=RD$, so $y=BD$ and $|f'(y)|=LD|B|$. For $D,L>0$ these witnesses also satisfy the exact rank-one requirement.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
