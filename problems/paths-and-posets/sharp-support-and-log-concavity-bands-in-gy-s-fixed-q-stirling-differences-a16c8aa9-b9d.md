# Sharp support and log-concavity bands in Gy's fixed q-Stirling differences

**Result with limited scope**

## Original problem

For all integers 1 <= j <= p <= n, both coefficient sequences of the two standard q-Stirling differences in Conjecture 5.2 are log-concave. Write c(N,K)=e_{N-K}([1]_q,...,[N-1]_q) and S(N,K)=h_{N-K}([1]_q,...,[K]_q), with [i]_q=1+q+...+q^(i-1). The first-kind difference is c(p+1,j+1)c(n+1,p+1)c(n,j)-c(p,j)c(n,p)c(n+1,j+1). The second-kind difference is S(p,j)S(n,p)S(n+1,j+1)-S(p+1,j+1)S(n+1,p+1)S(n,j). Each coefficient a_k must satisfy a_k^2>=a_{k-1}a_{k+1} at every interior index of that polynomial.

Use the particular [i]_q type A specialization and both original signs; keep zero polynomials for j=p or p=n vacuous. The weaker wording of numerical evidence about type B and the subsequent arbitrary-input question are separately scoped.

[https://math.colgate.edu/~integers/aa108/aa108.pdf#page=15](https://math.colgate.edu/~integers/aa108/aa108.pdf#page=15)

## Result

For both printed differences at every strict $1\le j<p<n$, the exact support, both end coefficients, and the stable upper-band formulas are determined below. With $d=n-j$, every coefficient minor is certified for $d=3,4$ and all $j$, in addition to the previous $d=2$ proof. At every fixed pair of gaps, eventual log-concavity in $j$ is equivalent to an exact reciprocal profile test, after proving strict scaled-interior and lower-end log-concavity. That test passes through $d=10$ and for every sufficiently large $d$, by a uniform analytic lemma over all profiles. The unrestricted original adjacent-coefficient assertion remains open. At a zero gap both literal differences vanish.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
