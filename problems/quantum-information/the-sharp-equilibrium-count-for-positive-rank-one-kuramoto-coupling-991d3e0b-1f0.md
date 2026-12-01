# The sharp equilibrium count for positive rank-one Kuramoto coupling

**Independently checked answer**

## Original problem

For every integer n >= 2, consider all fully coupled rank-one Kuramoto equilibrium systems with k=(k_1,...,k_n) in R_{>0}^n and omega=(omega_1,...,omega_n) in R^n such that sum_{nu=1}^n omega_nu=0 and omega != (0,...,0): omega_nu=(1/n) sum_{mu=1}^n k_nu k_mu sin(theta_nu-theta_mu) for nu=1,...,n. Count equilibria modulo the common phase shift theta -> theta+(phi,...,phi), using the representative convention sum_{mu=1}^n k_mu e^{i theta_mu} in R_{>=0}. Is the maximum possible number of such equilibria, over all admissible omega and k, exactly 2^n-binomial(n,n/2) when n is even and exactly 2^n-binomial(n-1,(n-1)/2) when n is odd?

[Section (conjecture)](https://arxiv.org/abs/1705.06568)

## Result

Thus the $2^N-1$ positive heavy-$+$ patterns at $t_*$ and the one positive heavy-$-$ pattern there each have one zero in $(t_*,t_\infty)$, for $2^N$ zeros there. In $(1,t_*)$, we additionally have a zero for every heavy-$+$ pattern with $m\le0$ except $m=-N$, and for every heavy-$-$ pattern with $m>0$ except $m=N$. These counts add to $2^N-2$, since the light sums $m\le0$ and $m>0$ partition the $2^N$ light sign patterns. These zeros are all strict-interior sign-crossing witnesses, and the disjoint intervals and distinct sign vectors make all $2^{N+1}-2$ resulting equilibrium representatives distinct. By the original Theorem 4.3 the maximum is exactly $2^n-2$. For every $n\ge4$ the binomial subtraction in Conjecture 4.14 exceeds 2, so this is a strict violation of the conjectured upper bound.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
