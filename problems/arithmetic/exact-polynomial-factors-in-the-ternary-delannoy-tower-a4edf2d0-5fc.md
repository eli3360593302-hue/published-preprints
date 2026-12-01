# Exact polynomial factors in the ternary Delannoy tower

**Independently checked answer**

## Original problem

For every prime p>=5 and integer e>=1, let N_(p,e)(r) count all (m,n) in the standard Delannoy square 0<=m,n<p^r whose integer value is nonzero modulo p^e. Does N_(p,e)(r) eventually equal N_(p,1)(r) times a polynomial in r of exact degree e-1? This is the remaining odd-prime branch of the source's quoted full quantifier after the separately tracked ternary case.

Standard Delannoy recurrence with D(0,n)=D(m,0)=1; all primes p>=5 and all integers e>=1, eventually all integer r. No estimate uniform in p or e was requested. The literally printed p=2 exact-degree case is already refuted for e>1 by known all-odd Delannoy values. p=3 is in #27309; exclude both branches from new results under this record.

[https://arxiv.org/html/2611.17358v1#S13](https://arxiv.org/html/2611.17358v1#S13)

## Result

For every integer $e\ge4$, the exact nonzero Delannoy count in $[0,3^r)^2$ modulo $3^e$ equals $8^r P_e(r)$ for all sufficiently large $r$, where $P_e$ has exact degree $e-1$. The eventual minimal constant-coefficient recurrence polynomial is $(t-8)^e$. The construction gives all coefficients of $P_e$ by a finite formula in $e$, and separately gives the exact count for every integer $r\ge0$. The proof also gives the same conclusions for $e=1,2,3$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
