# Sharpness of unconstrained two-factor entrywise ℓ₁ loss

[Read the full proof](../../proof-notes/2026-12-01/open-systems/sharpness-of-unconstrained-two-factor-entrywise-loss-3a3f8ce7-fe3.md)

**Independently checked answer**

## Original problem

Let m,n,r be positive integers and let M in R^{m x n} satisfy rank(M) <= r. For F:R^{m x r} x R^{n x r}->R defined by F(X,Y)=||XY^T-M||_1=sum_{i=1}^m sum_{j=1}^n |(XY^T)_{ij}-M_{ij}|, is F sharp in a neighborhood of its global-minimizer set S={(X,Y):XY^T=M}; that is, do there exist a neighborhood U of S and a constant alpha>0 such that F(X,Y) >= alpha dist((X,Y),S) for every (X,Y) in U?

[Section 1, Introduction](https://arxiv.org/abs/2211.14848v1)

## Result

Sharpness of unconstrained two-factor entrywise ℓ₁ loss.

The result concerns the unrestricted rectangular pair and the ordinary factor distance in Josz–Lai Eq. (1). The introductory reference to [Charisopoulos et al.](https://optimization-online.org/wp-content/uploads/2019/04/7176.pdf#page=38) concerns a one-factor exact-rank PSD problem XXᵀ and rowwise ℓ₂,₁ distance, where the orthogonal gauge is compact. The other cited approach, incremental weakly convex optimization, uses sharpness as a hypothesis or studies structured matrix-recovery instances. The [NeurIPS 2021 overspecified recovery result](https://proceedings.neurips.cc/paper_files/paper/2021/file/e13748298cfb23c19fdfd134a2221e7b-Paper.pdf) addresses recovery rates for a PSD Gaussian measurement model. The [later symmetric entrywise landscape result](https://arxiv.org/abs/2410.17487) concerns stationary points in a single-factor model. None of these statements gives uniform sharpness for the full unconstrained pair. The essential mechanisms here are the noncompact scaling gauge even at exact rank and vanishing first variation in redundant columns even for a fixed minimizer. Targeted title, author, exact contract and GitHub/Lean searches found no earlier presentation of these exact counterexamples.

The proposed sharpness fails for a fixed positive-entry rank-one matrix even at exact factor width. For a fixed rank-one positive-entry matrix with factor width two it additionally fails in every neighborhood of a particular finite minimizer, with exact quadratic scaling of the loss in the factor distance.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
