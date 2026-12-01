# Exact native fixed-height antidiagonal minima A219854 and A219855

**Independently checked answer**

## Original problem

Prove both printed fixed-height polynomial tails including complete coefficients.

Ternary input with ascending lex rows and descending lex columns, projected minimum center, horizontal pair and antidiagonal pair. Fix original height 3 or 4, let width n vary.

[Physical rows 3 and 4 of A219852, original A219854 and A219855 FORMULA](https://oeis.org/A219854)

## Result

Both fixed-height source rows of [A219852](https://oeis.org/A219852/internal): [A219854](https://oeis.org/A219854/internal) at physical height three and width $n>9$, and [A219855](https://oeis.org/A219855/internal) at height four and width $n>23$. The exact transfer computes every positive width, including the exceptions. Earlier public A219853 is narrower. Prior #27389 v4797/a4021 verifies the native fixed-width rows of the column formula, i.e. A219847/A219848; those formulas have degrees 11 and 29 instead of the 9 and 25 here. Same-scope GitHub exact names returned zero and direct LTS pages were absent.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
