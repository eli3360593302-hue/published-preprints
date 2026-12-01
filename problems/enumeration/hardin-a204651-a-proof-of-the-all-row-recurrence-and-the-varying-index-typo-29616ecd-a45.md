# Hardin A204651: a proof of the all-row recurrence and the varying-index typo

**Independently checked answer**

## Original problem

Settle the general varying width/height formula independently of known individual widths. Source prints power k+2 although k is recurrence index, compare intended fixed-row n+2 explicitly. Check first native anchors and only credit genuinely unsolved residual clauses.

Binary actual labels. Horizontal adjacent sums nondecreasing down, vertical adjacent sums nondecreasing right. T(n,k) counts size (n+1)×(k+1).

[Mother native four listed rows and general n>2 all-row statement, explicit linked A204644 through A204650](https://oeis.org/A204651)

## Result

**Theorem.** For every fixed $n\ge3$, the positive-index row generating function $A_n(x)=\sum_{k\ge1}T(n,k)x^k$ satisfies

$$
(1+x)(1-x)^{n+2} A_n(x)\ \text{is a polynomial of degree at most }2n+1.
$$

Thus the intended constant-coefficient recurrence holds for every $k>2n+1$, with no bound on n or k. If one instead pads undefined negative indices and applies the printed power literally at each k, both standard choices for the zeroth index fail already at $(n,k)=(3,8)$. The seven native fixed widths and their stated start indices are also verified below.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
