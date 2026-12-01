# Uniform signed recurrences for Hardin's monotone-difference rectangles

**Independently checked answer**

## Original problem

Certify full native signed recurrences and exact start for all fixed native k and n, plus common column and row annihilators for arbitrary fixed width and height if they truly extend. Check companion Barker formulas.

Literal (n+1)-by-(k+1) arrays over 0,1,2, n,k>=1; across adjacent rows horizontal signed differences are nondecreasing; across adjacent columns vertical difference magnitudes are nondecreasing. Keep both directional asymmetries.

[A250898 both %F groups; signed companions A250891–97 and A250899–905.](https://oeis.org/A250898)

## Result

Expand the block-triangular resolvent by increasing profile chains. This is a finite expansion: write D for the block diagonal of T and U for its strict profile part, then use $(I-zT)^{-1}=(I-zD)^{-1}\sum_{s=0}^4(zU(I-zD)^{-1})^s$. The block resolvent is $P_r/(1-rz)+(I-P_r)$ with $P_r=J_r/r$. In the column count each summand uses the denominator belonging to the chosen nonzero modes, which divides $Q_c=(1-z)^3(1-2z)^3(1-3z)$ by the chain bounds. The end row and column vectors are constant and annihilate every zero-mode projection at the first and last blocks. Therefore for s≥1 each surviving term has at least two denominator factors, while its explicit monomial z^s has degree s≤4. Multiplying by Q_c gives degree at most 7+4−2=9. For s=0 it gives degree at most 6. Removing index0 subtracts a constant times Q_c and preserves degree at most 9. This proves the exact signed order-7 relation from n≥10 for each fixed k.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
