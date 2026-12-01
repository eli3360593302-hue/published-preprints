# A finite-sample counterexample to the heterogeneous barycenter risk bound

**Independently checked answer**

## Original problem

Let (M,d) be a complete CAT(0) metric space and n >= 1 an integer. Let X_1,...,X_n be independent M-valued random variables, each satisfying E[d(X_i,x_0)^2] < infinity for some x_0 in M. Define b_i = argmin_{b in M} E[d(X_i,b)^2], sigma_i^2 = E[d(X_i,b_i)^2], the empirical barycenter hat b_n = argmin_{b in M} sum_{i=1}^n d(X_i,b)^2, and b_n^* = argmin_{b in M} sum_{i=1}^n d(b_i,b)^2. The variance-over-n scale arises in the shared-barycenter case, with an additional lower curvature bound used for empirical barycenters. Without requiring the b_i to coincide or imposing a lower curvature bound, is E[d(hat b_n,b_n^*)^2] <= (sum_{i=1}^n sigma_i^2)/n^2 always true?

Independent, not necessarily identically distributed; complete CAT(0) M, finite second moment for each Xi, no common population barycenter required.

[Section 4, after Theorem 4.3; quote: "Open question. Let X_1, . . . , X_n be independent random variables in M, with two moments. For each i = 1, . . . , n, let b_i be the barycenter of X_i and σ_i^2 = E\[d(X_i,b_i)^2\] its variance. Is it true that E\[d(\hat b_n,b_n^*)^2\] <= σ_n^2/n, where b_n^* is the barycenter of b_1, . . . , b_n and σ_n^2 = (σ_1^2+...+σ_n^2)/n, as in Theorem 4.1?"](https://arxiv.org/abs/2303.01144)

## Result

negative answer to the precise open question for heterogeneous independent observations in a complete CAT(0) space. The counterexample has $n=4$, bounded finite supports, and $1/4>1/8$ in the published comparison. Repeating blocks gives an error that stays exactly $1/4$ against a bound that tends to zero.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
