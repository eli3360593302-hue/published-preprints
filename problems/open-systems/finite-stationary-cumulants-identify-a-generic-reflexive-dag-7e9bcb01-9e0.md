# Finite stationary cumulants identify a generic reflexive DAG

[Read the full proof](../../proof-notes/2026-12-01/open-systems/finite-stationary-cumulants-identify-a-generic-reflexive-dag-7e9bcb01-9e0.md)

**Independently checked answer**

## Original problem

For each p, are arbitrary p-vertex reflexive DAGs generically structurally identifiable in the non-Gaussian graphical discrete Lyapunov model from some finite number of orders of stationary cumulants?

Reflexive DAGs on the same labelled p vertices, all stable transition matrices with prescribed structural entries, independent non-Gaussian noise coordinates independent over time, all moments and moment determinacy as in source, and their finite-coordinate Lebesgue-generic definition. Different candidates may have different noise laws.

[Explicit open question after Theorem 3.0.1, Section 3, Definitions 1.0.1 and Remark 1.0.1, Assumption 1.0.1, Eq. (13), Appendix B.2](https://arxiv.org/html/2610.25935v1#S3)

## Result

Yes. For every $p\ge2$, the stationary cumulants of orders $2,\dots,K$, with

$$
K=\max\{p^2,\,2p+1\},
\tag{1}
$$

give pairwise disjoint generic structural images of all reflexive DAGs on $p$ vertices. The exceptional sets can be taken to be finite unions of proper polynomial zero sets in the edge parameters and innovation cumulants of these same orders. The case $p=1$ is trivial. The source's distributional assumptions are sufficient, and the proof only uses finite moments through order $K$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
