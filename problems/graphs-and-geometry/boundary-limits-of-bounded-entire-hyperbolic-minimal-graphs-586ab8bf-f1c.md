# Boundary limits of bounded entire hyperbolic minimal graphs

**Independently checked answer**

## Original problem

Does every bounded C² minimal graph u over the complete Poincaré disk have a finite radial limit lim_(r→1)u(re^{iθ}) for Lebesgue-almost every θ?

Hyperbolic metric 4|dz|²/(1−|z|²)², height graph in H²×R, exact nonlinear minimal-graph PDE, no boundary regularity or positivity imposed.

[Collin–Rosenberg, conjecture printed p.2358; AIM #827 b2ec0fac](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/827-do-bounded-minimal-graphs-over-the-hyperbolic-disk-have-radial-limits-almost-everywhere.md)

## Result

The same slope bound yields finite limits also along each Euclidean nontangential approach to Lebesgue-almost every boundary point. To see this, let $\ell$ be the radial trace on the full-measure set from §2. Choose compact sets $K_m$ of circle measure tending to $2\pi$ on which the radial convergence is uniform. Egorov applied to the functions $\sup_{r\in [1-1/j,1)\cap\mathbb Q}|u(r e^{i\theta})-\ell(e^{i\theta})|$ gives these sets after inner regularity, and continuity in $r$ returns the result to all $r$. The trace is continuous on each $K_m$, since a sequence of continuous radial restrictions converges uniformly there. Almost every point $\zeta$ of $\bigcup_m K_m$ is a density point of a $K_m$ containing it. Fix such a point and a finite aperture bound $A$. For $z=r e^{i\theta}\to\zeta$ with $|z-\zeta|\le A(1-r)$, the circular distance of $e^{i\theta}$ to $K_m$ is $o(1-r)$. If it were at least $\epsilon(1-r)$ on a sequence, the missing arcs of radius $\epsilon(1-r)$ about $e^{i\theta}$ would occupy a fixed positive fraction of centered arcs of radius $O_A(1-r)$ about $\zeta$, contrary to density one. Take a closest $e^{i\theta'}\in K_m$. The circle arc at radius $r$ from $\theta$ to $\theta'$ has hyperbolic length at most $2r|\theta-\theta'|/(1-r^2)=o(1)$, so the two height values differ by $o(1)$. Uniform radial convergence in $K_m$ and continuity of $\ell|_{K_m}$ then show $u(z)\to\ell(\zeta)$. The density-point set is independent of aperture.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
