# The sine-power test objective is outside the nearly convex class

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-sine-power-test-objective-is-outside-the-nearly-convex-class-457d2ace-508.md)

**Independently checked answer**

## Original problem

Let J:R->R be J(x)=x^2/2-2 integral_0^x t(sin t)^14 dt. Does there exist constants 0<alpha<=L such that J has the unique global minimizer x*=0, |J'(x)|<=L|x| for every x in R, and beta(J,0,alpha)<= (1/4)sqrt(alpha^5/L^3), where beta(J,0,alpha)=inf_{g in P_alpha(0,J(0))} sup_{x!=0} 2|J(x)-g(x)|/x^2 and P_alpha(0,J(0)) is the set of all g in C^1(R) satisfying g(0)=J(0) and g'(x)x>=alpha x^2 for every x in R? Equivalently, is J^1_{7,1} (alpha,L)-nearly convex for some 0<alpha<=L under the paper's definition?

[Section 6.1](https://arxiv.org/abs/2505.03222)

## Result

The objective $J_{7,1}^1$ in Eq. (6.2) is not $(\alpha,L)$-nearly convex for any $0<\alpha\le L$ in Definition 3.3, with the authors' full infimum over $C^1$ comparison functions. The same argument excludes $J_{n,1}^1$ for every integer $1\le n\le7$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
