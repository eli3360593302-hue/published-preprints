# The BLZ count equals the lifted simultaneous ordinary-eigenvector rank

**Independently checked answer**

## Original problem

For each level n>=0 and beta in C, put h=(beta^2-1)/8, c=-2 and let V_h[n] be the grade-n Verma module. Let E_{2k+1,n}^{(beta)} be the span of ordinary eigenvectors of charge I_{2k+1} on the original entire V_h[n]. Let pi be the graded irreducible quotient by the radical of the Shapovalov form. Let b_n be the number of distinct original BLZ polynomials of momentum beta and level n, i.e. monic P(x) of degree 4n, P(0) nonzero, P(ix)=P(x), for which H_P of (5.1) has trivial local monodromy around all roots of P for every spectral energy. The assertion is b_n=dim pi(intersection_{k>=0} E_{2k+1,n}^{(beta)}).

Use original complex beta and all levels/charges (in particular integer momentum, where the Verma form and charges need not be semisimple). Take the intersection before projection; ordinary eigenvectors rather than generalized eigenvectors. Do not count zeros at the origin as BLZ in this contract; this differs from the continued-polynomial power sums of Q3.7. Distinguish empirical finite charge data from proof of all charges.

[§7.3 Conjecture 7.10, Eq.(7.47), Examples 7.9, Def.5.3, Cor5.13 (5.28), Eqs.(6.4)–(6.5), Shapovalov Eq.(7.37)](https://arxiv.org/html/2605.24563v3#S7.SS3)

## Result

We give the all-spin step directly for source Fourier normal ordering (7.3),(7.7),(7.8); no assumption about a truncation at the first three charges is needed. If $\delta=u'-u$, the two vacuum contractions of $A(u'),B(u)$ and $B(u'),A(u)$ are respectively

$$
\partial_\delta\frac{e^{b\delta/2}}{2\sinh(\delta/2)},
\qquad
-\partial_\delta\frac{e^{-b\delta/2}}{2\sinh(\delta/2)} .
$$

Their singular parts are $-1/\delta^2,+1/\delta^2$. In what follows $B_{p,q}$ denotes the bilinear of $\partial_u^p A,\partial_u^q B$ normal-ordered using these universal singular contractions only. It differs from the vacuum-normal bilinear by a scalar, analytic in $b$. In particular $B_{0,0}$ differs by $b^2/8-1/24$, whence $T=B_{0,0}-1/12$ in this convention.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
