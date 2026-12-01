# Exact cut criterion for the even-degree model count

**Result with limited scope**

## Original problem

For every integer n >= 3, let Delta_n = {p in R^(n+1) : p_0+...+p_n=1 and p_i >= 0 for i=0,...,n}. A rational one-dimensional model in Delta_m is the image of t in [0,1] under p(t)=(c_i t^(nu_i)(1-t)^(mu_i))_(i=0)^m, where c_i>0 and nu_i,mu_i are nonnegative integers; it is reduced if its exponent pairs (nu_i,mu_i) are pairwise distinct and are not (0,0), fundamental if its positive scalings c_i are uniquely determined by the identity sum_i p_i(t)=1, and has degree max_i(nu_i+mu_i). Let a_j be the number of fundamental models in Delta_j of degree 2j-1. Is the number of fundamental models in Delta_n of degree 2n-2 exactly 2(a_1a_(n-1)+a_2a_(n-2)+...+a_(n-1)a_1)?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 6, Conjecture 6.5; quote: "Conjecture 6.5. In Proposition 6.4, equality holds."](https://arxiv.org/abs/2507.18686)

## Result

For an integer e≥1 the bound on the number of terms is ceil((e+3)/2). The total N is the sum of the two normalized factor term counts minus one. If m is even, both m and d−m are even and the combined necessary count is d/2+3>N. Thus m is odd, and both factors attain their odd sharp counts. In particular Q had no constant. The decomposition is unique because m is the exponent of the non-top pure power and the support cut forces each term into its part. Moreover x^d identifies the orientation, so the reflection images are disjoint from the original orientations. Consequently the number of composed members is exactly 2 sum_{j=1}^{n−1} a_j a_{n−j} with d=2n−2, and the equality equivalent to exhaustiveness of the support condition.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
