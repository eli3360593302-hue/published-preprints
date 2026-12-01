# 23449 — the equal-characteristic Schur-multiplier pattern fails at n=7

**Independently checked answer**

## Original problem

For every integer n >= 2, let R_n = F_2[X]/(X^n), where F_2 is the field with two elements, and let SL_2(R_n) be the group of 2 by 2 matrices over R_n with determinant 1. The GAP computations give H_2(SL_2(R_n), Z) isomorphic to (Z/2)^n for 2 <= n <= 5, where H_2(-, Z) is the Schur multiplier. Does the isomorphism H_2(SL_2(F_2[X]/(X^n)), Z) isomorphic to (Z/2)^n hold for every n >= 2?

[Remark 5.8](https://arxiv.org/abs/2510.03946)

## Result

23449 — the equal-characteristic Schur-multiplier pattern fails at n=7.

For G=SL_2(F_2[t]/(t^7)), dim_F2(H_2(G,Z)/2 H_2(G,Z))≤6. Thus the proposed isomorphism with (Z/2)^7 is impossible. A certified upper bound suffices for the original universal question. No assertion is made about the full integral invariant factors.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
