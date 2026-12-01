# Strict monotonicity of the conic sparsification function along proper faces

[Read the full proof](../../proof-notes/2026-12-01/open-systems/strict-monotonicity-of-the-conic-sparsification-function-along-proper-faces-b244ebee-e3c.md)

**Independently checked answer**

## Original problem

Let K be any closed convex cone, and let F be any face of K. For each closed convex cone C and each \epsilon\in(0,1), define \sparse_C(\epsilon) as the infimum, over all non-increasing upper-semicontinuous functions \alpha:(0,1)\to\mathbb R such that for every finite family x_1,\ldots,x_m\in C with \sum_{i=1}^m x_i=e\in\operatorname{relint}(C), there are S\subseteq\{1,\ldots,m\} with |S|\leq\alpha(\epsilon) and positive scalars \lambda_i (i\in S) satisfying (1-\epsilon)e\preceq_C\sum_{i\in S}\lambda_i x_i\preceq_C(1+\epsilon)e, where x\preceq_C y means y-x\in C. It is known that \sparse_F(\epsilon)\leq\sparse_K(\epsilon) for all \epsilon\in(0,1) if F is projectionally exposed (there is an idempotent linear map \pi:\operatorname{span}(K)\to\operatorname{span}(K) with \pi(K)=F) or amenable (there is \kappa>0 such that d(x,F)\leq\kappa d(x,K) for every x\in\operatorname{span}(F)). Are either of these hypotheses necessary: does \sparse_F(\epsilon)\leq\sparse_K(\epsilon) hold for every face F of every closed convex cone K and every \epsilon\in(0,1), and can this inequality be strict for proper faces?

[Section 9](https://arxiv.org/abs/2512.21812)

## Result

James Saunderson, [arXiv:2512.21812v1](https://arxiv.org/html/2512.21812v1), §9 “Faces,” Question For every finite-dimensional closed convex cone $K$, every nonempty proper face $F\subsetneq K$, and every $\epsilon\in(0,1)$, the answer is

$$
\textsc{sp}_{F}(\epsilon)+1\le \textsc{sp}_{K}(\epsilon).
$$

For $F=K$ there is equality. Neither projectional exposure nor amenability is required. The loss of one is sharp, for instance for a coordinate ray in the two-dimensional nonnegative orthant.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
