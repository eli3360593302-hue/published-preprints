# Symmetric data give nonunique constrained optimal transport maps

[Research question card](../../../problems/open-systems/symmetric-data-give-nonunique-constrained-optimal-transport-maps-035a8b4e-52a.md)

## Original problem

For every integer d >= 2, does there exist mu,nu in P_2(R^d), with mu << Leb^d, a constant L > 0, and a nonempty class G of L-Lipschitz maps g:R^d -> R^d that is closed for locally uniform convergence and consists of gradients of convex functions Leb^d-almost everywhere, such that W_2^2(g#mu,nu) is finite for at least one g in G but the minimisation problem min_{g in G} W_2^2(g#mu,nu) has two minimisers that are not equal mu-almost everywhere? This would show that, unlike the proved case nu = mu, uniqueness is not guaranteed in general for d >= 2 even under these favourable assumptions.

[2.6 Discussion on Uniqueness](https://arxiv.org/abs/2407.13445v2)

## Result

Tanguy–Desolneux–Delon [arXiv:2407.13445v2, §2.6, closing conjecture](https://arxiv.org/html/2407.13445v2#S2.SS6) and the [published paper](https://doi.org/10.1051/cocv/2025057). In every dimension $d\ge2$, the minimization may have at least two distinct optimizers even if both measures have everywhere positive smooth densities and the class is the full convex class of gradients of $\ell$-strongly convex potentials with Lipschitz constant at most $L$, for any prescribed $0\le\ell<L$. Setting $\ell=0$ gives the full convex-gradient class.

## Proof and verification

Author proof by the Sol High co-research seat. Independent review pending.

**Scope.** Tanguy–Desolneux–Delon [arXiv:2407.13445v2, §2.6, closing conjecture](https://arxiv.org/html/2407.13445v2#S2.SS6) and the [published paper](https://doi.org/10.1051/cocv/2025057). In every dimension \(d\ge2\), the minimization may have at least two distinct optimizers even if both measures have everywhere positive smooth densities and the class is the full convex class of gradients of \(\ell\)-strongly convex potentials with Lipschitz constant at most \(L\), for any prescribed \(0\le\ell<L\). Setting \(\ell=0\) gives the full convex-gradient class.

## 1. Symmetry and a lower bound on invariant maps

It suffices to take \(L=1\) and write \(m=\ell/L\), since rescaling all outputs and the target by \(L\) multiplies the objective by \(L^2\). Fix \(0\le m<1\). Let \(G_m\) consist of all continuously differentiable \(m\)-strongly convex potential gradients with Lipschitz constant at most \(1\). This is equivalent to requiring a globally Lipschitz \(g\) that agrees Lebesgue-a.e. with such a gradient, because the continuous representative of the distributional gradient of a finite convex potential makes the potential \(C^1\).

Let \(S\) be a fair sign and \(Z\) a standard \(d\)-dimensional Gaussian independent of \(S\), and define
\[
 X=S e_1+\sigma Z,\qquad Y=S M e_2+\sigma Z,\qquad
 \mu=\operatorname{Law}(X),\quad \nu=\operatorname{Law}(Y).
\]
Here \(M=1/(1-m)\), \(\Delta=(1-m^2)/2\), and \(\sigma=\Delta/(8M)>0\). Both marginals are invariant under reflection \(R\) of the second coordinate and have everywhere positive smooth densities. If \(g=\nabla\varphi\), then \(R g R=\nabla(\varphi\circ R)\) is in the same class. Orthogonal invariance of the squared Euclidean cost and the marginals gives
\[
 \mathrm W_2^2((R g R)_\#\mu,\nu)=\mathrm W_2^2(g_\#\mu,\nu).
\]
If \(g=R g R\), then \(g_2=0\) on the hyperplane \(x_2=0\). The Lipschitz bound gives \(|g_2(x)|\le |x_2|\) everywhere. The second coordinate of \(g_\#\mu\) thus has \(L^2\) norm at most \(\sigma\), whereas that of \(\nu\) has norm \(\sqrt{M^2+\sigma^2}\). The \(L^2\) reverse triangle inequality under each transport coupling gives
\[
 \mathrm W_2^2(g_\#\mu,\nu)
 \ge (\sqrt{M^2+\sigma^2}-\sigma)^2
 \ge M^2-2M\sigma=M^2-\Delta/4 .
 \tag{1}
\]

## 2. An admissible map with strictly lower cost

Set \(v=(e_1-e_2)/\sqrt2\) and \(A=I-(1-m)vv^{\mathsf T}\). This matrix is symmetric with eigenvalues \(m,1,\ldots,1\), so \(g(x)=Ax\) is admissible, and \(A e_1=(1+m)e_1/2+(1-m)e_2/2\). The common sign and noise in \((AX,Y)\) give an admissible coupling. Its cost is
\[
 \mathbb E\|AX-Y\|^2
 =\|A e_1-M e_2\|^2+\sigma^2\|A-I\|_{\mathrm F}^2
 =M^2-\Delta+\sigma^2(1-m)^2.
 \tag{2}
\]
The last equality uses \(M(1-m)=1\) and \(((1+m)^2+(1-m)^2)/4=(1+m^2)/2\). Since \(\sigma^2(1-m)^2\le\Delta/64\), (2) is strictly smaller than the bound (1). In the original problem, this single feasible competitor suffices to exclude every invariant map from the minimizer set.

## 3. Attainment and distinctness

The class \(G_m\) is nonempty and closed under locally uniform convergence. For closure, normalize the \(C^1\) potentials at zero, and recover their values by integrating their gradients along line segments. Local uniform convergence of the gradients gives local uniform convergence of these potentials and the line integral identity for the limit. The limiting potential is \(C^1\) with gradient the limiting map, and the strong convexity and Lipschitz inequalities pass to the limit.

For a minimizing sequence \(g_k\), boundedness of \(W_2(g_{k\#}\mu,\nu)\) bounds \(\|g_k(X)\|_{L^2}\) by the triangle inequality with the point mass at zero. The Lipschitz condition gives \(\|g_k(0)\|\le\|g_k(X)\|_{L^2}+\|X\|_{L^2}\). A diagonal Arzelà–Ascoli subsequence converges locally uniformly to \(g_*\in G_m\). All the maps are bounded by the same affine growth envelope, so dominated convergence for the coupling given by the same input \(X\) gives \(W_2(g_{k\#}\mu,g_{*\#}\mu)\to0\). Thus \(g_*\) attains the minimum.

The two minimizers \(g_*\) and \(R g_* R\) are different by (1)–(2). Because both are continuous and \(\mu\) has full support, they are different on a set of positive \(\mu\)-measure. This is nonuniqueness in exactly the original \(L^2(\mu)\) sense, using a full gradient class. The minimum is positive: a zero minimum would give two convex gradients transporting the same absolutely continuous source exactly to the same target, contradicting uniqueness of the Brenier map. At the excluded calibration \(m=1\), strong monotonicity and the Lipschitz bound force \(g(x)-g(y)=x-y\), by equality in Cauchy–Schwarz. Only translations remain, and the quadratic cost over translations has its unique minimizer at the difference of the two means.

## 4. Source boundary and reusable step

The paper already gives two maps with identical output laws in a discrete example and proves uniqueness for a convex gradient class when \(\nu=\mu\). The two minimizers here have different output laws by the Brenier theorem. The counterexample keeps both measures regular and shows a strict separation between all symmetry-invariant maps and one admissible nonsymmetric map. The author's [November 2025 dissertation](https://eloitanguy.github.io/assets/pdf/manuscript_eloi.pdf), Chapter B.I.2.6, retains the exact conjecture and its chapter outlook (p. 194) still lists uniqueness as future work. Searches of the paper's citations and the authors' later publication lists located no same-contract example.

The transport comparison can be reused when the target puts order-one mass in a coordinate odd under a shared reflection, the source is thin in that coordinate, and an allowed mixed-direction map has a strictly better actual coupling. Equality of objectives along the symmetry orbit then yields multiple true minimizers after establishing compactness.
