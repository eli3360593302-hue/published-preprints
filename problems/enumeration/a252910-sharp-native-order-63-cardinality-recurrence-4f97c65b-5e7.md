# A252910: sharp native order-63 cardinality recurrence

**Independently checked answer**

## Original problem

Prove native 63-lag at every n≥65 and determine minimal eventual order and sharp start. Establish corresponding row axis if the predicate is transpose invariant.

Board (n+2)x(k+2), n,k≥1, colors 0..3 named in row-major first occurrence; H and V exactly two, D one or two, anti two or three distinct values in every contiguous straight length-three triple.

[A252910 %F fixed k=1; A252905 exact linked lag file.](https://oeis.org/A252910)

## Result

The attached source file gives $P(t)=t^{63}-\sum_{i=1}^{63}c_i t^{63-i}$. Using exact Horner evaluation of $v_j=P(T_j)1$, the checker finds 18 and 63 scan states (for j=2 and j=4, respectively), with 33 and 227 nonzero orbit adjacencies. It verifies $T_j^2v_j=0$ at both palettes. For n≥64 the scalar lag residual equals $(p_4^t T_4^{n-63}v_4+6p_2^t T_2^{n-63}v_2)/24$; at n=64 it equals 339738624 and is nonzero. This pays the exact onset 65 for all positive native strips, by multiplying the proven zero vectors. This is an unbounded transfer statement, not just a term fit. The attached code checks every term displayed in the native companion and verifies 3 by 3 canonical count 238 by literal enumeration. There the labeled counts at the two palettes are 66 and 5316.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
