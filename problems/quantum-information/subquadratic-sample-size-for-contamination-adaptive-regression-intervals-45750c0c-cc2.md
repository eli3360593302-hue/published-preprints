# Subquadratic sample size for contamination-adaptive regression intervals

[Read the full proof](../../proof-notes/2026-12-01/quantum-information/subquadratic-sample-size-for-contamination-adaptive-regression-intervals-45750c0c-cc2.md)

**Independently checked answer**

## Original problem

For i.i.d. observations satisfying y_i=X_i^T b+z_i, where b=(beta,theta^T)^T in R^p, beta is a specified regression coefficient, X_i=(x_i,w_i^T)^T is independent of z_i and has symmetric sub-Gaussian one-dimensional projections with nondegenerate truncated second moments, and z_i iid~(1-epsilon)N(0,1)+epsilon Q for an arbitrary contamination distribution Q and an unknown contamination proportion epsilon in [0,1), what is the minimax sample-size requirement, as a function of p and epsilon, for constructing a confidence interval for beta that has coverage at least 1-alpha uniformly over Q and length of order 1/sqrt(n(1-epsilon)^2), for every alpha in (0,1)? In particular, is the sufficient condition p^2/[n(1-epsilon)^4] <= c for the paper's procedure information-theoretically necessary even without computational constraints, or can another procedure achieve this guarantee under a strictly weaker dependence on p and/or epsilon?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 2, Main Results; quote: "In contrast, under Huber’s contamination model (2), the optimal sample complexity for confidence interval construction remains unknown. In particular, it is unclear whether the quadratic dependence on p is information-theoretically necessary, even without computational constraints, or whether it can be improved by alternative procedures. Establishing the exact dependence on p and epsilon, as well as understanding possible gaps between information-theoretic and computational limits, are important"](https://arxiv.org/abs/2511.07605)

## Result

Under the exact original Assumption A and i.i.d. noise $qN(0,1)+(1-q)Q$, $q=1-\epsilon\in(0,1]$, there is one interval procedure using neither $q$ nor $Q$ such that for every fixed $0<\eta<1$, constants $A,C$ depending only on $\eta$ and the design constants give

$$
\Pr\left\{\beta\in I,\ |I|\le \frac{C}{\sqrt n q}\right\}\ge1-\eta
  \qquad \text{if } n\ge A p^{3/2}q^{-3}.
$$

The condition is strictly weaker in dimension and contamination than the one in the paper. This resolves the original quadratic-necessity question. The precise minimax transition exponent remains open here.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
