# Uniform sufficient decrease can fail for the exponential retraction on a complete curve

[Research question card](../../../problems/open-systems/uniform-sufficient-decrease-can-fail-for-the-exponential-retraction-on-a-complete-curve-d10fd583-421.md)

## Original problem

Let M be a non-compact Riemannian submanifold of a Euclidean space, let f:M -> R have a Euclidean gradient that is Lipschitz continuous on conv(M), and let R(t)=R(X,tE) be a retraction curve for every X in M and E in T_X M, with R(0)=X and R'(0)=E. Writing grad f(X) for the Riemannian gradient defined by <grad f(X),V>_X=<nabla f(X),V> for every V in T_X M, does there exist a universal T_R>0 and a universal positive constant Lhat such that, for every X in M, every E in T_X M, and every t in [0,T_R], f(R(X,tE)) <= f(X)+t<grad f(X),E>_X+(Lhat/2)t^2||E||_F^2? This inequality is known when M is a compact Riemannian submanifold and f has Lipschitz-continuous gradient on conv(M).

[Section 3.1](https://arxiv.org/abs/1705.09059)

## Result

A counterexample to the universal noncompact extension of (3.4). The submanifold is smooth, closed, connected and complete with its induced Euclidean metric. The retraction is the globally defined Riemannian exponential, and the objective has a constant ambient gradient, bounded objective values on the curve and an attained minimum. The failure holds with unit tangent directions.

## Proof and verification

Negative resolution of Jiang, Ma, So and Zhang, [arXiv:1705.09059v1, §3.1 after Lemma 3.2, printed p. 5](https://arxiv.org/pdf/1705.09059#page=5).

**Scope.** A counterexample to the universal noncompact extension of (3.4). The submanifold is smooth, closed, connected and complete with its induced Euclidean metric. The retraction is the globally defined Riemannian exponential, and the objective has a constant ambient gradient, bounded objective values on the curve and an attained minimum. The failure holds with unit tangent directions.

The question asks whether there can be a single positive $T_R$ for the displayed noncompact extension, with the finite quadratic constant $\widehat L$ and the step bound uniform in the base point and tangent direction. We show that no pair $T_R>0$, $\widehat L<\infty$ works for one fixed problem. Equation (3.4), in the induced metric for $R_x(tE)=\exp_x(tE)$, is
$$
f(\exp_x(tE))\le f(x)+t\langle\operatorname{grad} f(x),E\rangle
                  +\tfrac12\widehat L\,t^2\lVert E\rVert^2.
\tag{1}
$$

Take the graph $M=\{(u,h(u)):u\in\mathbb R\}$ with $h(u)=\sin(u^2)$ and the ambient objective $f(u,y)=y$. This is a smooth properly embedded graph. Its global arc coordinate
$$
s(u)=\int_0^u\sqrt{1+h'(v)^2}\,dv
$$
is a smooth increasing diffeomorphism $\mathbb R\to\mathbb R$, since $s'(u)\ge1$. It identifies the induced Riemannian line isometrically with the ordinary real line. Write $u(s)$ for its inverse. Thus geodesics are arc-length translations and the exponential is globally defined on all of $TM$. The ambient single-sample objective meets the Euclidean gradient Lipschitz and norm bounds with constants $L=1$ and $C=1$, even on all $\mathbb R^2$. On $M$ it takes values in $[-1,1]$ and reaches $-1$.

Set $u_n=\sqrt{3\pi/2+2\pi n}$, $s_n=s(u_n)$ and $x_n=(u_n,h(u_n))$, with $n\ge0$. At $u_n$,
$$
h'(u_n)=2u_n\cos(u_n^2)=0,\qquad
h''(u_n)=2\cos(u_n^2)-4u_n^2\sin(u_n^2)=4u_n^2 .
$$
The increasing unit tangent $E_n$ at $x_n$ is $(1,0)$. Along the geodesic in this direction define $F_n(t)=h(u(s_n+t))$. It satisfies
$$
F_n'(0)=0,\qquad F_n''(0)=h''(u_n)u'(s_n)^2=4u_n^2
$$
because $u'(s_n)=1$ and the other chain rule term contains $h'(u_n)=0$. Consequently
$$
\lim_{t\downarrow0}\frac{2\big(f(\exp_{x_n}(tE_n))-f(x_n)
   -t\langle\operatorname{grad}f(x_n),E_n\rangle\big)}{t^2}
=4u_n^2.
$$
If (1) held on any common interval $[0,T_R]$ with $T_R>0$, the last expression would be at most $\widehat L$ for every $n$. Its divergence is the contradiction. The exponential still satisfies the uniform first-order displacement bound (3.1) with $L_1=1$ by ambient chord length at most arc length. Ambient curvature at the selected bases produces the unbounded second-order term. The original conditional implication from (3.1)–(3.2) still applies when both uniform retraction bounds are independently available.

Prior check. Boumal, Absil and Cartis, [*Global rates of convergence for nonconvex optimization on manifolds*](https://doi.org/10.1093/imanum/drx080), Assumption 2.6 and Lemma 2.7, directly assume a uniform pullback Taylor bound and verify it under a compact embedded-manifold hypothesis. Criscitiello and Boumal, [*An accelerated first-order method for non-convex optimization on manifolds*](https://arxiv.org/abs/2008.02252), use explicit Riemannian/geometric assumptions for exponential pullback smoothness. Neither cited result supplies a counterexample with (3.4)'s Euclidean-gradient hypothesis. Exact original citation and counterexample searches returned these related assumptions rather than a directly matching construction.
