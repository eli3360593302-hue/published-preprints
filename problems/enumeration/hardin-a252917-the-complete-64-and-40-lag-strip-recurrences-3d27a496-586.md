# Hardin A252917: the complete 64- and 40-lag strip recurrences

**Independently checked answer**

## Original problem

Prove both native empirical signed recurrences at the stated initial indices for unbounded other dimension, and determine their minimum eventual orders and earliest valid starts.

Positive n,k; board (n+2)x(k+2), colors 0..3 named by first row-major occurrence. Each native consecutive triple in H has 2 or3 distinct; V has1 or2; either diagonal has exactly2.

[A252917 %F fixed width3 and fixed height3; A252913 linked order64, A252918 inline order40.](https://oeis.org/A252917)

## Result

The determinants are nonzero over the rationals. The recurrence from d+2 and its nonzero last lag make the companion update invertible for all further shifts of these blocks. Thus a truly smaller eventual order, which would make all sufficiently late determinants of size d singular, is excluded. Exact literal canonical enumeration gives 754 at 3 by 3, and the two labeled counts there are 114 and 17412. The checker verifies all available displayed companion data as well. The two distinct sets of triple cardinalities after transposition explain why the characteristic orders and boundary terms need separate checks.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
