# Nontrivial PSD-leading aggregations detect a proper convex hull under hidden hyperplane convexity

**Independently checked answer**

## Original problem

Let n≥3 and m≥2 be integers. For i=1,…,m, let A_i be a real symmetric n×n matrix, b_i∈R^n, c_i∈R, and f_i(x)=xᵀA_ix+2b_iᵀx+c_i. Set S={x∈R^n:f_i(x)<0 for every i}, and assume S is nonempty. Write Q_i=[A_i b_i; b_iᵀ c_i], and assume that for every linear hyperplane H⊂R^{n+1}, the set {(zᵀQ_1z,…,zᵀQ_mz):z∈H} is convex. A nonzero λ∈R^m with λ_i≥0 and Σ_iλ_iA_i⪰0 gives a certificate that conv(S)≠R^n whenever Σ_iλ_if_i is not a negative constant; if no such λ exists, the convexity assumption implies conv(S)=R^n. In the remaining case, where at least one such λ exists but Σ_iλ_if_i is a strictly negative constant function for every such λ, must conv(S)=R^n?

[Section 2.3, Hidden hyperplane convexity and obtaining convex hull from aggregations](https://arxiv.org/abs/2210.01722v2)

## Result

Full affirmative resolution of Conjecture 3.3 for every finite system of strict real quadratic inequalities with nonempty feasible set and the stated hidden hyperplane convexity. In particular, the case where all nonnegative PSD-leading combinations give strictly negative constants still forces the convex hull to be all of $\mathbb R^n$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
