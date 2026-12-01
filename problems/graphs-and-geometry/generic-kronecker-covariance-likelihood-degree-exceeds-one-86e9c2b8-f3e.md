# Generic Kronecker covariance likelihood degree exceeds one

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/generic-kronecker-covariance-likelihood-degree-exceeds-one-86e9c2b8-f3e.md)

**Independently checked answer**

## Original problem

Fix integers m_2 >= 2, k > 1, and n >= m_2 k - 1, and set m_1 = n m_2 - k. For data Y_1,...,Y_n in R^(m_1 x m_2) from the mean-zero Kronecker covariance model vec(Y_i) ~ N(0,Sigma_2 tensor-product Sigma_1), let K_j = Sigma_j^(-1) and consider the score equations of the Kronecker log-likelihood L(K_2 tensor-product K_1) = n m_2 log det(K_1) + n m_1 log det(K_2) - tr(sum_{i=1}^n K_1 Y_i K_2 Y_i^T), complexified and counted modulo the scaling (K_2,K_1) -> (cK_2,c^(-1)K_1). An explicit data set in this regime has multiple but finitely many complex solutions. Prove that there is a proper algebraic variety V in (R^(m_1 x m_2))^n such that, for every data set outside V, the score equations have finitely many projective complex solutions and more than one of them; equivalently, prove that the Kronecker model's ML degree, defined as the generic number of such solutions, is greater than one.

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 5, Conclusion and Open Questions; quote: "While Proposition 4.4 only makes a statement about ML multiplicity we hypothesize that this proposition also shows that the ML degree is larger than one."](https://arxiv.org/abs/2401.08280)

## Result

Every integer $m=m_2\ge 2,\ k\ge2,\ n\ge mk-1,\ m_1=nm-k$. For real data outside a proper algebraic subset, the complex score equations on invertible symmetric precision factors, modulo reciprocal scalar multiplication, have a finite set of strictly more than one solutions.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
