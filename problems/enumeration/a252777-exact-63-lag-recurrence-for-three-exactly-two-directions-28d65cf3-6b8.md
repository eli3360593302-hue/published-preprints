# A252777: exact 63-lag recurrence for three exactly-two directions

**Independently checked answer**

## Original problem

Establish the signed width-three recurrence at all prescribed n≥65, least eventual order and earliest onset, and exact transposed axis if invariant.

Positive n,k, original (n+2)x(k+2) table over 0..3 under row-major first use. Each H, V and NW-SE straight triple contains exactly two colors. No antidiagonal predicate.

[A252777 %F and A252771 %H exact signed order-63 attachment for fixed k=1.](https://oeis.org/A252777)

## Result

The [original table](https://oeis.org/A252777) counts positive parameter (n+2) by (k+2) boards on four colors, named by first row-major occurrence. Every consecutive triple is required to contain exactly two colors in the horizontal, vertical and northwest-to-southeast directions. The other diagonal is unrestricted. Its [published 63-lag list](https://oeis.org/A252771/a252771.txt) for k=1 holds at every n≥65, fails at n=64 and has least eventual order 63. The fixed-height three axis has the same sequence.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
