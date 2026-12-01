# Hardin A234658. Four native recurrences and a common minimal order 23 from width 4

**Independently checked answer**

## Original problem

Prove the signed recurrences of minimal orders 5/15/21/23 at the original widths and every native legal length; prove the width-one Barker generating function.

Literal free (n+1)x(k+1) boards over 0..5 with n>=1, fixed k=1..4. Local condition on every contiguous square: absolute difference between the two diagonal sums is exactly 4, with equal neighbours allowed.

[A234658 %F named widths and A234651, A234652, A234653, A234654 exact signed lags.](https://oeis.org/A234658)

## Result

Original alphabet $0,\ldots,5$, with every square's diagonal and antidiagonal sums differing by exactly $4$ in absolute value. The signed recurrences at widths $1,\ldots,4$ hold at all native positive heights and have least eventual orders $5,15,21,23$. The same signed order-23 recurrence is minimal at every fixed width $k\ge4$; transposition gives the analogous statement at every fixed height. The width-one Barker generating function is exact.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
