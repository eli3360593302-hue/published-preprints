# A sparse two-factor model with no 2-delightful term order

**Independently checked answer**

## Original problem

For each sparse two-factor factor-analysis graph G, does some term order satisfy in(I_1 * I_2)=in(I_1)*in(I_2) for the source sparse one-factor toric component ideals and their join? A graph for which no term order works refutes the universal question.

Common off-diagonal polynomial ring over the source characteristic-zero field. Same term order for both component ideals and their join; all monomial term orders allowed. Variables corresponding to edges outside a component are in its one-factor ideal.

[Drton–Grosdos–Portakal–Sturma Algebraic Sparse Factor Analysis arXiv:2312.14762v3 §4.1 Question 1 printed p.23; SIAM 10.1137/23M1626517](https://arxiv.org/pdf/2312.14762v3#page=23)

## Result

Fix any common term order. Among the three quadratic monomials $ux\,yz,\ uy\,xz,\ uz\,xy$, exactly one is standard for $I_1$. All three have the same nonzero image and each nonleast one is the leading monomial of its difference with the least. The least cannot be an initial monomial since the homogeneous kernel restricted to this four-vertex squarefree grade consists precisely of combinations of the three whose coefficients sum to zero, after discarding the zero-image variables. In the five-vertex example there are no such variables in this grade. If there are additional observables, they cannot occur in this grade either. In particular $I_1$ supplies at most one unmatched choice of $x,y,z$. The same statement holds for $vx\,yz,\ vy\,xz,\ vz\,xy$ in $I_2$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
