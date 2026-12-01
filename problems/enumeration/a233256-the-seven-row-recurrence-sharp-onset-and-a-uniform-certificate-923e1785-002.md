# A233256: the seven-row recurrence, sharp onset, and a uniform certificate

**Independently checked answer**

## Original problem

Prove all named signed recurrences with their stated onsets for arbitrarily long strips, find the least eventual orders, and resolve original companion closed forms and generating functions.

n and k are positive. Rows/columns of 0..5 arrays, equal or summing-to-5 neighbors forbidden horizontally and antidiagonally, and first appearances as in source.

[A233256 %F columns 1–7 and rows 1–7; A233251–55 and A233257–62 native signed attachments and Barker variants.](https://oeis.org/A233256)

## Result

Original [A233256](https://oeis.org/A233256). On positive n by k arrays over 0,...,5, horizontally or antidiagonally adjacent entries may be neither equal nor complements summing to 5. Impose the northwest value 0 and the specified row-major first appearances. The newly resolved published clause is the 28-lag recurrence in A233262, the seven-row case. It holds from length 35 and fails at length 34, and its eventual order is exactly 28. The uniform certificate also reconstructs all thirteen other recurrences. Their external coverage and the supplementary minimality or sharp-onset checks are identified below.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
