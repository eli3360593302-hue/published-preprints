# No finite amplification constant for convex gradient flows in a fixed strictly convex norm

**Mathematics checked, prior coverage under review**

## Original problem

Let n>=1 and let (R^n,||.||) be a strictly convex, possibly asymmetric normed space, meaning ||x||>=0 with equality only at x=0, ||cx||=c||x|| for c>0, and ||x+y||<=||x||+||y||. For every convex locally Lipschitz f:R^n->R, call xi:[0,T)->R^n a gradient curve if, for every 0<s<t<T, f(xi(t))=f(xi(s))-(1/2)int_s^t |xi'|^2(r)dr-(1/2)int_s^t |df|^2(xi(r))dr, where |xi'|(r)=limsup_{rho->r} ||xi(max{r,rho})-xi(min{r,rho})||/|r-rho| and |df|(x)=limsup_{y->x} max{f(x)-f(y),0}/||y-x||. Does there exist a constant C>1, depending only on ||.|| (in particular, on its strength of convexity), such that for every T>0, every such f, every pair of its gradient curves xi,zeta:[0,T)->R^n, and every t in [0,T), ||zeta(t)-xi(t)||<=C||zeta(0)-xi(0)||?

[Section 1](https://arxiv.org/abs/2311.15152)

## Result

Theorem 3.1 of the same source characterizes factor-one nonexpansiveness. Corollary 3.2 uses time rescaling to exclude time factors having infimum at most 1. Neither gives unbounded ratios in one fixed norm. Ohta–Sturm, arXiv:1009.2312, treats skew convexity and noncontraction of a different flow in Wasserstein distance; it does not prove (3.3) false for the deterministic normed-space curves here. The cited successors arXiv:2503.19652 (Hadamard/Gromov-hyperbolic proximal flows) and arXiv:2606.16376 (mirror flows for metric-measure $p$-Laplacian eigenproblems) have different models. The published book chapter metadata, https://doi.org/10.1007/978-981-95-2550-8_11, confirms the corresponding June 2026 publication and references, but the final §3 text was not accessible in the checked publisher and preview routes. Any unresolved edition priority is distinct from the explicit original arXiv contract and exact counterexample.

The universal assertion is false on the fixed symmetric strictly and uniformly convex norm $\|\cdot\|_{4/3}$ on $\mathbb R^3$. The potentials are globally Lipschitz maxima of two affine functions. Both curves exist past the common observation time $t=1$. The norm is fixed throughout, while the amplification can exceed every constant.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
