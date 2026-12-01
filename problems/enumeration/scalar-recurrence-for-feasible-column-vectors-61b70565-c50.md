# Scalar recurrence for feasible column vectors

[Read the full proof](../../proof-notes/2026-12-01/enumeration/scalar-recurrence-for-feasible-column-vectors-61b70565-c50.md)

**Independently checked answer**

## Original problem

Give a recurrence for |T(m)|, the number of feasible six-label column vectors of length m. Original states no recurrence known after m=1–7 counts.

Feasible here means avoids precisely the consecutively printed pairs and triples; same alphabet and column order as original. This is not fixed-height optimization or unweighted stone columns.

[§3, printed p13, immediately after definition and examples of T(m), prose after Figure 14 and before Definition 3.1.](https://arxiv.org/html/2502.00134v1#S3)

## Result

For all $m\ge0$, with the empty vector included at $m=0$, the number $t_m=|T(m)|$ has generating function

$$
T(z)=
\frac{1+z-4z^2-2z^4+z^5}
     {1-5z+3z^2+2z^3+3z^4+2z^5-z^6}.
$$

Equivalently $t_0,\ldots,t_5=1,6,23,95,389,1595$ and for every $m\ge6$

$$
t_m=5t_{m-1}-3t_{m-2}-2t_{m-3}-3t_{m-4}-2t_{m-5}+t_{m-6}.
$$

The order six is minimal among eventual constant-coefficient linear recurrences.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
