# Schur squares in the nonexceptional H-Toeplitz family are never subnormal

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/schur-squares-in-the-nonexceptional-h-toeplitz-family-are-never-subnormal-fc2f1c68-1c4.md)

**Independently checked answer**

## Original problem

For k∈N, 2^k−1<s<2^{k+1}−1 and j≥1, the weighted shift with weights a_n²=(2^n+1/j)/(2^n+(s+1)/j) (Schur square of W_j(s)) is never subnormal?

W_j(s) is k-hyponormal but not (k+1)-hyponormal (source); the Schur square is at least k-hyponormal.

[Section 3, Remarks](https://arxiv.org/abs/2409.12395)

## Result

Benhida–Exner–Lee–Lee, [arXiv:2409.12395v1](https://arxiv.org/html/2409.12395v1#S3), §3 last paragraph referring expressly to Theorem 2.1 and the displayed weights in §2.1.3, conjecture that the indicated Schur products of two shifts of fixed finite hyponormality cannot be subnormal. The two factors are identical here. For every $j\ge1$ (so in particular for every legal orbit founder), each $k\ge1$ and $2^k-1<s<2^{k+1}-1$, the orbit-weight sequence is

$$
w_n=\left(\sqrt{\frac{2^n+1/j}{2^n+(s+1)/j}}\right)^2,\qquad n\ge0.
$$

The conjecture holds. The proof includes the potentially problematic endpoint $j=1$, without using a Taylor expansion at its unshifted boundary argument.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
