# Exact polynomial factors in the ternary Delannoy tower

**Independently checked answer**

## Original problem

For standard Delannoy numbers with D(0,n)=D(m,0)=1 and interior D(m,n)=D(m-1,n)+D(m,n-1)+D(m-1,n-1), determine how the exact counting recurrence and polynomial factor of N_e(r)=#{0<=m,n<3^r:D(m,n) nonzero mod 3^e} depend on e>=4. In particular settle the p=3 higher-tower branch of the cited conjecture, whether for every e>=4 there is a polynomial P_e(r) of exact degree e-1 with N_e(r)=8^r P_e(r) for all sufficiently large r.

Every integer e>=4 and eventually every integer r; square lower edges included and upper edges excluded. Exact residue zero/nonzero, standard unit boundaries. Minimal automaton size is a separate issue and is excluded from this counting card. The odd-prime question beyond p=3 is separate; the literal all-prime exact-degree formulation has the explicitly documented p=2 exception.

[https://arxiv.org/html/2611.17358v1#S13](https://arxiv.org/html/2611.17358v1#S13)

## Result

For every integer $e\ge4$, the exact nonzero Delannoy count in $[0,3^r)^2$ modulo $3^e$ equals $8^r P_e(r)$ for all sufficiently large $r$, where $P_e$ has exact degree $e-1$. The eventual minimal constant-coefficient recurrence polynomial is $(t-8)^e$. The construction gives all coefficients of $P_e$ by a finite formula in $e$, and separately gives the exact count for every integer $r\ge0$. The proof also gives the same conclusions for $e=1,2,3$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
