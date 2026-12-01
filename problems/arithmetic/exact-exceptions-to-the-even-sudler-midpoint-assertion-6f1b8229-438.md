# Exact exceptions to the even Sudler midpoint assertion

**Independently checked answer**

## Original problem

For every even integer n>=0, for P_n(q)=product_{k=1}^n(1-q^k), the maximum absolute coefficient is attained at the coefficients of q^floor(n(n+1)/4) and q^ceil(n(n+1)/4). For n divisible by 4 the two indices coincide. The claim allows other ties, including at small n.

All nonnegative even n and all polynomial exponent positions. Preserve both nearest central integers when n(n+1)/4 is a half-integer. No assertion of an exclusive maximum for small n or of the least maximizing index.

[https://www.tandfonline.com/doi/abs/10.1080/10586458.2020.1776177](https://oeis.org/A160089/internal)

## Result

For every even integer $n\ge0$, the coefficient at each nearest integer to $n(n+1)/4$ attains the maximum absolute coefficient of $\prod_{j=1}^n(1-q^j)$ if and only if $n\notin\{6,10,18\}$. For each even $n\ge34$, these are the only maximizing indices.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
