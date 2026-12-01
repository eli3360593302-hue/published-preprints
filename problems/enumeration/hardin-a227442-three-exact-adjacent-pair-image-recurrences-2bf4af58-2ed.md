# Hardin A227442: three exact adjacent-pair image recurrences

**Independently checked answer**

## Original problem

Settle complete three empirical recurrence columns and Barker width-two generating function for all n.

Binary underlying board (n+1)×(k+1) unrestricted. Count distinct n×k masks indicating an adjacent pair of ones and another adjacent pair of zeros in each 2×2 block.

[Mother empirical k1 through k3, A227438 Barker width2 and A227439 width3.](https://oeis.org/A227442)

## Result

At $k=3$ the exact subset transfer has 14 states and 98 labelled edges, with 10 refined states after grouping by identical outgoing multiplicities into each class. For $Q=1-\sum c_ix^i$ with the printed signed A227439 vector, the exact residual has last nonzero coefficient $-31$ at degree 9 and then a full-dimension all-zero block. Cayley–Hamilton gives all later zeros since the residual is a fixed linear observation on powers of the transfer. The width-two and width-three exact replay matches all 420 native terms and confirms degree-preserving prime coprimality of both denominators with their resulting numerators. This proves the minimal orders. Their highest numerator terms are respectively $6x^3$ and $-31x^9$, so entry begins at the first fully defined positive-lag index in each case.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
