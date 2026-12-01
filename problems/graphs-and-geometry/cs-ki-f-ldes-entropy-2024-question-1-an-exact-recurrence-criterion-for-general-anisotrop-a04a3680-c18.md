# Csáki–Földes Entropy 2024 Question 1: an exact recurrence criterion for general anisotropic walks

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/cs-ki-f-ldes-entropy-2024-question-1-an-exact-recurrence-criterion-for-general-anisotrop-a04a3680-c18.md)

**Independently checked answer**

## Original problem 1

Give a necessary and sufficient condition for recurrence of the specified 2D nearest-neighbor row-anisotropic random walk.

All posited vertical probabilities 0<p_j≤1/2; horizontal probability 1/2−p_j in each direction on row j; at least one p_j<1/2. No lower p_j bound, no regularity or symmetry in j, and rows with p_j=1/2 are admissible.

[Csáki–Földes, Entropy 26 (2024), 1082, §2 p.3 Question 1, walk defined in §1 Eq. (1).](https://www.mdpi.com/1099-4300/26/12/1082/pdf?version=1733931085#page=3)

## Original problem 2

If S=∑_{k≥0}(∑_{j=−k}^k 1/p_j)^{−1}<∞, is the anisotropic nearest-neighbour walk on Z² transient?

Deterministic p_j∈(0,1/2] with inf_j p_j<1/2 per original setting. From (x,j) take either vertical step with probability p_j each and either horizontal step with probability 1/2−p_j each. No prescribed regular growth of the row sums.

[Endre Csáki, Antónia Földes and Pál Révész, Some results and problems for anisotropic random walks on the plane, arXiv:1501.02966v1 §1.2 Conjecture 1.1, model (1.1), criterion (1.8).](https://arxiv.org/abs/1501.02966)

## Result

### Exact recurrence test for row-anisotropic walks

**Answer.** Set $S_n=\sum_{|j|\le n}1/p_j$. The walk is recurrent if and only if

$$
\sum_{n=1}^{\infty}\frac{1}{\sqrt{nS_n}}=\infty .
\tag{1}
$$

The same formula gives recurrence in the additional, excluded case $p_j=1/2$ for every $j$, when the walk reduces to the one-dimensional simple symmetric walk in its starting column.

Evidence · Proof checked independently within the stated scope.

### A recurrent anisotropic walk with a finite Csáki–Földes–Révész series

Strict counterexample to the universal implication in [Csáki–Földes–Révész, arXiv:1501.02966v1, §1.2 Conjecture 1.1 and equation (1.8)](https://arxiv.org/html/1501.02966v1#S1.SS2). The environment is deterministic, symmetric in the row coordinate, and all four nearest-neighbor transition probabilities are strictly positive. The same construction distinguishes the exact recurrence threshold and the original series threshold in one explicit family.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
