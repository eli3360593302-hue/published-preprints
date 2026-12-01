# Native minimal order 18 for A252904

**Independently checked answer**

## Original problem

Certify the published signed order-18 recurrence on the width-three sequence for all positive indices where the lags exist, and its minimum order and equivalent transpose.

Native positive (n+2)x(k+2) boards on 0..3 with color names assigned by first global row-major appearance. H and V triples have exactly two distinct colors. All diagonals unrestricted.

[A252904 §FORMULA and signed A252899 companion §FORMULA.](https://oeis.org/A252904)

## Result

The 18 by 18 Hankel determinant at index 1 equals 325361092 modulo 1000000007. The recurrence is already valid on the shifts of this matrix, so each shift multiplies its determinant by a nonzero factor given by the last lag. Every sufficiently late fit of lower order would force those same Hankel determinants to vanish. This establishes minimality. A252777 and A252910 have additional diagonal conditions and different first terms and least orders. The sequence in A236029 has first term 384 as well, but a different local statistic and second term. Exact native accessions, GitHub PR and shared production records did not reveal an identical signed proof.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
