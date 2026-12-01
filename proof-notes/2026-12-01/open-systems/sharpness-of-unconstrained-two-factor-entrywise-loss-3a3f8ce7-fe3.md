# Sharpness of unconstrained two-factor entrywise ℓ₁ loss

[Research question card](../../../problems/open-systems/sharpness-of-unconstrained-two-factor-entrywise-loss-3a3f8ce7-fe3.md)

## Original problem

Let m,n,r be positive integers and let M in R^{m x n} satisfy rank(M) <= r. For F:R^{m x r} x R^{n x r}->R defined by F(X,Y)=||XY^T-M||_1=sum_{i=1}^m sum_{j=1}^n |(XY^T)_{ij}-M_{ij}|, is F sharp in a neighborhood of its global-minimizer set S={(X,Y):XY^T=M}; that is, do there exist a neighborhood U of S and a constant alpha>0 such that F(X,Y) >= alpha dist((X,Y),S) for every (X,Y) in U?

[Section 1, Introduction](https://arxiv.org/abs/2211.14848v1)

## Result

Sharpness of unconstrained two-factor entrywise ℓ₁ loss.

The result concerns the unrestricted rectangular pair and the ordinary factor distance in Josz–Lai Eq. (1). The introductory reference to [Charisopoulos et al.](https://optimization-online.org/wp-content/uploads/2019/04/7176.pdf#page=38) concerns a one-factor exact-rank PSD problem XXᵀ and rowwise ℓ₂,₁ distance, where the orthogonal gauge is compact. The other cited approach, incremental weakly convex optimization, uses sharpness as a hypothesis or studies structured matrix-recovery instances. The [NeurIPS 2021 overspecified recovery result](https://proceedings.neurips.cc/paper_files/paper/2021/file/e13748298cfb23c19fdfd134a2221e7b-Paper.pdf) addresses recovery rates for a PSD Gaussian measurement model. The [later symmetric entrywise landscape result](https://arxiv.org/abs/2410.17487) concerns stationary points in a single-factor model. None of these statements gives uniform sharpness for the full unconstrained pair. The essential mechanisms here are the noncompact scaling gauge even at exact rank and vanishing first variation in redundant columns even for a fixed minimizer. Targeted title, author, exact contract and GitHub/Lean searches found no earlier presentation of these exact counterexamples.

The proposed sharpness fails for a fixed positive-entry rank-one matrix even at exact factor width. For a fixed rank-one positive-entry matrix with factor width two it additionally fails in every neighborhood of a particular finite minimizer, with exact quadratic scaling of the loss in the factor distance.

## Proof and verification

Cédric Josz and Lexiao Lai, [arXiv:2211.14848v1, Introduction, paragraph following Eq. (1)](https://arxiv.org/html/2211.14848v1#S1), also in their [published paper](https://par.nsf.gov/servlets/purl/10352598). For M of rank at most the factor width r, consider F(X,Y)=‖XYᵀ−M‖₁ entrywise. The question is whether one positive sharpness constant works on a neighborhood of the entire exact-factor set S, as stated in the problem statement.

**Scope.** The proposed sharpness fails for a fixed positive-entry rank-one matrix even at exact factor width. For a fixed rank-one positive-entry matrix with factor width two it additionally fails in every neighborhood of a particular finite minimizer, with exact quadratic scaling of the loss in the factor distance.

## 1. Exact rank one and the full minimizing set

Let m=2, n=r=1. Write u=(1,1)ᵀ/√2, w=(1,−1)ᵀ/√2, and fix M=u. The feasible minimizers are exactly
$$
S=\{(tu,1/t): t\in\mathbb R\setminus\{0\}\}.
$$
For any T>0 and h≠0, take X=Tu+hw and Y=1/T. The exact entrywise objective is |h|‖w‖₁/T=√2|h|/T. Every exact minimizer has its X-coordinate in the line spanned by u, so the Euclidean product distance is at least |h|. The feasible pair (Tu,1/T) attains that distance, hence dist((X,Y),S)=|h| exactly.

If a fixed α>0 and any open neighborhood U of S supported the conjectured bound, choose T>√2/α first. Since (Tu,1/T) belongs to U, all sufficiently small h of either sign give a point in U. The loss to distance ratio is nonetheless √2/T<α. No uniform tube or lower bound on the size of U was used. The example has no zero entries of M, so the failure coexists with the absence of spurious local minima in the source's Theorem 1.

## 2. Failure even at a fixed minimizer for an overspecified factor

Take m=n=r=2 and the same orthonormal u,w. Fix M=uuᵀ, with every entry equal to 1/2. For 0<h<1 set X_h=Y_h=[u,h w]. Then
$$
F(X_h,Y_h)=h^2\|ww^\top\|_1=2h^2.
$$
If the Euclidean product distance from (X_h,Y_h) to some (X',Y') is less than h, each individual spectral-norm perturbation is less than the least singular value h. Both perturbed two-by-two matrices remain invertible, so their product cannot equal M. The pair ([u,0],Y_h) attains distance h and is exact. Thus dist((X_h,Y_h),S)=h, while (X_h,Y_h) converges to the fixed minimizer ([u,0],[u,0]). In particular, even pointwise linear sharpness fails at this minimizer. Along this path any estimate dist≤C F^s with s>1/2 is impossible.

## Scope of prior claims

The result concerns the unrestricted rectangular pair and the ordinary factor distance in Josz–Lai Eq. (1). The introductory reference to [Charisopoulos et al.](https://optimization-online.org/wp-content/uploads/2019/04/7176.pdf#page=38) concerns a one-factor exact-rank PSD problem XXᵀ and rowwise ℓ₂,₁ distance, where the orthogonal gauge is compact. The other cited approach, incremental weakly convex optimization, uses sharpness as a hypothesis or studies structured matrix-recovery instances. The [NeurIPS 2021 overspecified recovery result](https://proceedings.neurips.cc/paper_files/paper/2021/file/e13748298cfb23c19fdfd134a2221e7b-Paper.pdf) addresses recovery rates for a PSD Gaussian measurement model. The [later symmetric entrywise landscape result](https://arxiv.org/abs/2410.17487) concerns stationary points in a single-factor model. None of these statements gives uniform sharpness for the full unconstrained pair. The essential mechanisms here are the noncompact scaling gauge even at exact rank and vanishing first variation in redundant columns even for a fixed minimizer. Targeted title, author, exact contract and GitHub/Lean searches found no earlier presentation of these exact counterexamples.
