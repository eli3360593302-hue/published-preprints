# A constant Shor relaxation gap for random Gaussian-spectrum QCQPs

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-constant-shor-relaxation-gap-for-random-gaussian-spectrum-qcqps-e11d434b-65c.md)

**Independently checked answer**

## Original problem

For each n, consider the QCQP min_{x in R^n} x^T Cx+2c^T x subject to x^T A_i x+2a_i^T x \le b_i for i=1,...,m, augmented, for an arbitrary finite rho>0, by x^T x \le rho^2. Let its Shor relaxation be min C bullet X+2c^T x subject to A_i bullet X+2a_i^T x \le b_i (i=1,...,m), x^T x \le rho^2 relaxed as I bullet X \le rho^2, and Y(x,X):=[[1,x^T],[x,X]] \succeq 0; let r^* be the smallest rank of an optimal Y(x,X). Suppose C and each A_i are generated with eigenvalues independently distributed as standard Gaussian random variables, and c,a_1,...,a_m,b are independently chosen so that the QCQP feasible set is nonempty and the Shor relaxation has a nonempty interior feasible set. If m \le n^q for a fixed positive integer q, is it true that Prob(r^*=1) \to 1 as n \to infinity?

[Section 4, Random General QCQPs](https://arxiv.org/abs/1802.02688v2)

## Result

Burer–Ye, [arXiv:1802.02688v2, §4 final conjecture after Theorem 3](https://arxiv.org/html/1802.02688v2#S4). When the objective matrix is drawn with the same independent standard Gaussian eigenvalue law as the constraint matrices, the stated feasibility and independence conditions on the linear data do not guarantee rank-one exactness with high probability. The construction works for every fixed finite positive radius and with a linear number of constraints. Independent Haar eigenvectors and independent absolutely continuous linear data can be used.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
