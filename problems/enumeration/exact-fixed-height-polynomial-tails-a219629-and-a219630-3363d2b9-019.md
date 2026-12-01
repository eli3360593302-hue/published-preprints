# Exact fixed-height polynomial tails A219629 and A219630

**Independently checked answer**

## Original problem

Prove both explicitly posted fixed-height polynomial tails (degrees 16 and 48).

Fixed physical heights 3 and 4, arbitrary positive width n, ternary input with both lex axes increasing. Minimum over center, horizontal pair and antidiagonal pair.

[Rows 3 and 4 of A219627, separate native statements A219629 and A219630 FORMULA](https://oeis.org/A219629)

## Result

The parser verifies the literal source polynomials, of degrees $16,48$, at every one of $D$ successive integers starting at $10,30$ respectively. Since each rational-series sequence and its candidate polynomial have homogeneous zero $D$-th backward differences beyond $9+D,29+D$, these initial intervals certify the entire two infinite tails. The nonzero numerator at $N+D$ in each case forces failure at the preceding height $N=9,29$. The replay also checks all 210 and 145 provided native table entries.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
