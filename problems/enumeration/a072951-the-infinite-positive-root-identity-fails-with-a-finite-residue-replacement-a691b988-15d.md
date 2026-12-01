# A072951: the infinite positive-root identity fails, with a finite residue replacement

**Independently checked answer**

## Original problem

Disprove or establish the original unrestricted infinite positive-real-root identity of A072951. Provide rigorous, all-complex finite residue replacement with error, and identify precisely the covered positive coefficients transferred to A227635.

n>=1, A072951 as compositions with part spread <=1 or given binomial sum; v_k>1 solves v^k=v+1 and positive amplitudes as in native

[A072951 history v1 (2003-05-16) literal COMMENTS infinite positive sum, current #32 retains it; related A227635 asymptotic credited rather than counted](https://oeis.org/A227635)

## Result

Indeed A227635 counts every composition with parts in $\{j,j+1\}$ for each $j\ge1$. A composition of spread exactly one occurs once. A constant composition with common part $d$ occurs twice if $d\ge2$, in $j=d-1$ and $j=d$, and once if $d=1$. This proves the divisor correction. For each fixed $j$ the unrestricted choices contribute $H_j(x)/(1-H_j(x))$, $H_j(x)=x^j(1+x)$. Alternatively this same series is obtained directly from A227635 by expanding the denominators and resumming over the original index. The divisor generating function has no poles in $|x|<1$ because $\tau(n)\le n$. For any fixed $R<1$, all sufficiently large $j$ obey $\max_{|x|\le R}|H_j(x)|\le 1/2$, and the tail is uniformly bounded by a geometric series. Thus only finitely many $j$'s can contribute poles in the closed disk. Their poles are simple because the only nonzero root of $H'_j$ is $-j/(j+1)$, where $|H_j|<1$. They are disjoint inside the unit disk since common roots for different $j$'s would have modulus 1. At a pole $z$, the singular part is $1/[zH'_j(z)(1-x/z)]$. Subtracting all such terms inside $R$, applying Cauchy's estimate on the boundary, and using $zH'_j(z)=j+z/(1+z)$ proves the expansion.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
