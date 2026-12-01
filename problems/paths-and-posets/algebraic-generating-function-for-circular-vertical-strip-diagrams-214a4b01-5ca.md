# algebraic generating function for circular vertical-strip diagrams

[Read the full proof](../../proof-notes/2026-12-01/paths-and-posets/algebraic-generating-function-for-circular-vertical-strip-diagrams-214a4b01-5ca.md)

**Independently checked answer**

## Original problem

Find a closed formula or generating function for counts of circular vertical-strip diagrams of size n, beginning 1,9,65,449,3009,19721.

Labelled (rooted) circular area sequences of length n, each eligible outer corner may independently be marked strict or remain unmarked, no weak mark. Preserve actual labels, no rotation quotient, no same-polynomial quotient.

[Open Problem 15, p.12, after Corollary 14; Definition 2 fixes cyclic area sequences and p.10 defines outer corners.](https://arxiv.org/pdf/1705.10353v2#page=12)

## Result

**Local corner count.** For indices modulo $n$, put $a_i=h$. The usual arcs of row $i$ have lengths $1,\ldots,h$. An outer corner must be its first absent cell of length $h+1$, because its left-neighbor cell of length one less must be present; the main diagonal provides this neighbor when $h=0$. The allowed lengths of off-diagonal cells are $1,\ldots,n-1$, so no corner exists when $h=n-1$. For the other immediate subinterval the arc from $i+1$ to $i+h+1$ has length $h$, so the corner exists if and only if $a_{i+1}\ge h$, including the diagonal case $h=0$. This is exactly the outer-corner rule of AP p.10, including across the cyclic boundary. Each legal corner has the two weight choices $1,u$ independently. There is no off-diagonal cell at size one.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
