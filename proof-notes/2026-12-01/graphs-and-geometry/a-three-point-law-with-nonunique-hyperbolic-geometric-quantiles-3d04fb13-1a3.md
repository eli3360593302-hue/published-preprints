# A three-point law with nonunique hyperbolic geometric quantiles

[Research question card](../../../problems/graphs-and-geometry/a-three-point-law-with-nonunique-hyperbolic-geometric-quantiles-3d04fb13-1a3.md)

## Original problem

Let M be a Hadamard manifold, let X be an M-valued random element such that E[\rho(X,p^*;\beta^*,\xi^*)]<\infty for some p^*\in M, \beta^*\in[0,1), and \xi^*\in\partial M, and fix \beta\in[0,1) and \xi\in\partial M. For p\in M, define \rho(x,p;\beta,\xi)=d(p,x)+\beta d(p,x)\cos(\angle_p(x,\xi)), where \angle_p(x,\xi) is the Alexandrov angle between the geodesic from p to x and the unique geodesic ray in \xi issuing from p, and define G^{\beta,\xi}(p)=E[\rho(X,p;\beta,\xi)]. Although G^{\beta,\xi} need not be convex, is it quasiconvex in p and, if the law of X is not supported on any geodesic of M, strictly quasiconvex (hence with a unique (\beta,\xi)-quantile)?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 4.1, Remark 4.1; quote: "However, based on this empirical evidence, we suspect that ρ(x, ·; β, ξ) may be quasiconvex, and strictly so when the distribution is not supported on a geodesic."](https://arxiv.org/abs/2312.10870)

## Result

There is a positive three-point probability law on the real hyperbolic plane, with noncollinear support, such that its parameter-based Shin–Oh population loss at $\beta=1/2$ has at least two global minima, one of which is isolated. Consequently the loss is not geodesically quasiconvex. This answers the expected-loss conjecture in the first two public preprints and also the nondegenerate uniqueness conjecture retained in the fourth preprint.

## Proof and verification

**Scope.** There is a positive three-point probability law on the real hyperbolic plane, with noncollinear support, such that its parameter-based Shin–Oh population loss at \(\beta=1/2\) has at least two global minima, one of which is isolated. Consequently the loss is not geodesically quasiconvex. This answers the expected-loss conjecture in the first two public preprints and also the nondegenerate uniqueness conjecture retained in the fourth preprint.

## Original contracts and first test

[Shin–Oh arXiv:2312.10870v1, manuscript p.10, §3.1 after Eq. (4)](https://arxiv.org/pdf/2312.10870v1#page=12) and [v2 §3.1 after Eq. (4)](https://arxiv.org/html/2312.10870v2#S3.SS1) explicitly conjecture quasiconvexity of the population loss \(G^{\beta,\xi}(p)=\mathbb E[\rho(X,p;\beta,\xi)]\), strict for laws whose support is not contained in a geodesic. The v3 Remark 4.1 notation uses \(\rho(x,\cdot;\beta,\xi)\) while still qualifying strictness by the distribution of the random point. The original expected-loss scope is exact in v1/v2. [v4 Remark 2 in §4.1](https://arxiv.org/html/2312.10870v4#S4.SS1) replaces the claim with uniqueness for a nondegenerate law. The two historical formulations are covered by the one witness below; pointwise quasiconvexity of each individual atom is not asserted or adjudicated. The population loss uses \(\rho(x,p;\beta,\xi)=d(x,p)(1+\beta\cos\angle_p(x,\xi))\). The decisive first test is the geodesic second derivative for a reflected pair of remote atoms, keeping the visual endpoint fixed.

## A smooth reflected-pair contribution with negative curvature along its axis

In the hyperboloid model of curvature \(-1\), set
\[
 \gamma(t)=(\cosh t,\sinh t,0),\qquad A=\gamma(0),\qquad \xi=\gamma(+\infty).
\]
The Lorentz form has signs \((- + +)\). Fix \(r=8\), \(q=1/2\), \(\beta=1/2\), and take the two reflected atoms
\[
 X_\pm=(\cosh r,\ q\sinh r,\ \pm\sqrt{1-q^2}\sinh r).
\]
The three points \(A,X_+,X_-\) do not lie on any one geodesic: the two rays from \(A\) through \(X_\pm\) have distinct and nonopposite unit tangent directions \((q,\pm\sqrt{1-q^2})\) in its tangent plane. Define
\[
 B(p)=\tfrac12[\rho(X_+,p;\beta,\xi)+\rho(X_-,p;\beta,\xi)].
\]
It is smooth near \(A\). Reflection in the geodesic \(\gamma\) fixes \(\xi\) and swaps \(X_\pm\); hence \(\nabla B(A)\) has zero normal component to \(\gamma\).

For either off-axis atom, \(d(t)=d(X_\pm,\gamma(t))\) obeys \(\cosh d(t)=\cosh r\cosh t-q\sinh r\sinh t\). First variation gives \(\cos\angle_{\gamma(t)}(X_\pm,\xi)=-d'(t)\). Thus \(f(t)=B(\gamma(t))=d(t)(1-\beta d'(t))\). Differentiation of the cosh formula gives
\[
 d'(0)=-q,\qquad d''(t)=(1-d'(t)^2)\coth d(t),\qquad
 d'''(0)=q(1-q^2)(2+3\operatorname{csch}^2 r).
\]
In particular \(m=f'(0)=-q-\beta(q^2+r(1-q^2)\coth r)<0\), and
\[
 f''(0)=(1-q^2)\big[(1+3\beta q)\coth r-\beta rq(2+3\operatorname{csch}^2r)\big]<0.
\]
For the strict last bound, \(\coth 8<2\) gives the bracket \(<(7/4)2-(8/4)2=-1/2\). By reflection \(\nabla B(A)=m\gamma'(0)\). For some strictly positive sufficiently small \(t_0\) we therefore have \(f(t_0)-f(0)<mt_0\).

## Tuning the mass before local stability is lost

For \(0\le w<1\) consider the law assigning mass \(1-w\) to \(A\) and mass \(w/2\) to each \(X_\pm\); write its loss as
\[
 G_w(p)=(1-w)\rho(A,p;\beta,\xi)+wB(p).
\]
Set \(\kappa=1-\beta=1/2\), and \(w_*=\kappa/(\kappa-m)\in(0,1)\). On the positive axis \(\gamma(t)\) with \(t>0\), the direction to \(A\) is exactly opposite \(\xi\), so \(\rho(A,\gamma(t);\beta,\xi)=\kappa t\). Thus at \(w=w_*\),
\[
 G_{w_*}(\gamma(t_0))-G_{w_*}(A)
 < t_0[(1-w_*)\kappa+w_*m]=0.
\]
The left side is affine in \(w\). Choose \(w_1\in(0,w_*)\) close enough to \(w_*\) so that the same strict inequality remains true at \(w_1\).

At the same time \(A\) remains a uniformly strict local minimum for all \(0\le w\le w_1\). Indeed \((1-w_1)\kappa-w_1|m|>0\), so choose \(\epsilon>0\) with \(c=(1-w_1)\kappa-w_1(|m|+\epsilon)>0\). Smoothness and \(\|\nabla B(A)\|=|m|\) give, for \(d(p,A)<\delta\) with some \(\delta>0\),
\[
 B(p)-B(A)\ \ge -(|m|+\epsilon)d(p,A),\qquad
 G_w(p)-G_w(A)\ \ge c\,d(p,A).
\]
The second inequality uses \(\rho(A,p;\beta,\xi)\ge\kappa d(p,A)\), simultaneously in every direction. One may take \(\delta<t_0\).

## Existence of an isolated minimizer and a second one at equal value

On the whole plane \(G_w(p)\ge(1-w_1)\kappa d(p,A)\), because \(B(p)\ge0\). Also \(G_w(A)=wB(A)\le B(A)\). Choose \(R>\max\{t_0,(B(A)+1)/[(1-w_1)\kappa]\}\). Then \(G_w(p)>G_w(A)\) off the ball of radius \(R\), uniformly for \(w\in[0,w_1]\). The annulus \(K=\{p:\delta\le d(p,A)\le R\}\) is compact by properness. The map
\[
 h(w)=\min_{p\in K}\big(G_w(p)-G_w(A)\big)
\]
is continuous since the functions inside the minimum depend continuously and uniformly on \(w\) on this compact set. It is strictly positive at \(w=0\) by the distance lower bound and strictly negative at \(w=w_1\) by \(\gamma(t_0)\). Therefore some \(w_c\in(0,w_1)\) has \(h(w_c)=0\). At that weight, the point \(A\) and at least one point \(p_c\in K\) both globally minimize the population loss. The local lower bound isolates \(A\) from every other global minimizer in its punctured \(\delta\)-neighborhood.

A short initial portion of the geodesic from \(A\) to \(p_c\) has strictly greater loss than both endpoints, giving a violation of even weak geodesic quasiconvexity. All masses are strictly positive, and the law is finitely supported, satisfying every integrability assumption on the loss. The same weight \(w_c\) refutes nondegenerate uniqueness and quasiconvexity.

## Closest prior and reuse

[JRSS B DOI 10.1093/jrsssb/qkag121](https://academic.oup.com/jrsssb/advance-article-abstract/doi/10.1093/jrsssb/qkag121/8759078) has accessible publisher abstract and article metadata. The v4 posted author text retains the uniqueness conjecture in Remark 2 and requires it in the applicable asymptotic statements. The authors' [data-based notion arXiv:2506.12534](https://arxiv.org/abs/2506.12534) is a distinct loss. The author [source repository](https://github.com/hayoungshin1/Quantiles-on-Hadamard-spaces) provides experiments and has no issue or release settling the target located in this check. Exact ID plus quasiconvexity or nonunique quantile searches checked current public preprints, the journal record, the author's own follow-up, GitHub/Lean, MathDB, clawrXiv and Hexagon queries. No same-scope counterexample appeared in accessed results. Earlier author observations of nonconvexity do not establish failure of quasiconvexity or nonunique minima. The known median result at \(\beta=0\) and Euclidean results do not cover this witness.

The general device is to combine a differentiable contribution with a cusp whose one-sided slope is sharp in a prescribed direction. A strict chord advantage in that same direction puts a competitor below the atom before the atom loses its direction-uniform local minimum. Coercivity and a compact comparison then force a tied global minimum at an intermediate weight.
