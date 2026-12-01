# A252882: minimal orders 48 and 29 with three colors

**Independently checked answer**

## Original problem

Prove both native signed empirical relations for all allowed positive recurrence indices and show minimum eventual orders.

All native (n+2)x(k+2), n,k≥1, palette 0..2, color names introduced in row-major first-appearance order. H 2 or3, V 1 or2, both diagonals exactly2 distinct colors per contiguous triple.

[A252882 two %F groups, exact signed lists A252877 and A252883.](https://oeis.org/A252882)

## Result

A determinant is computed from the exact first terms of the normalized sequence. The nonzero last lag at each order implies the companion update of the Hankel block remains invertible on every shift from its indicated start. A strictly smaller eventual recurrence would force the large determinant to vanish at all sufficiently late shifts. This gives the exact least orders. The checker also enumerates the literal 3 by 3 board for 510 representatives and agrees with every displayed native companion term.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
