# Exact fixed-width lexical-mistake polynomials of A278676

**Independently checked answer**

## Original problem

Prove or refute all original explicit coefficient lists A278671, A278672, A278673 and A278674, across their complete height range.

All positive heights and the named fixed widths. Alphabet 0 through 1, ascending lex rows and descending lex columns, exactly 1 failed adjacent comparisons.

[A278676 FORMULA and explicit native columns 3–6](https://oeis.org/A278676)

## Result

Write $Q=q^w$ and $H=Q-\sum_{j=1}^{w-1}q^j+w-1$. By the descending-column degree argument audited in #27379 v4786/a4014, the first mistake-free increasing run has size at most $H$, attained uniquely by the greedy legal scan. A scan that accepted more previous legal rows has at most the competitors' unresolved flags. The skipped ranks before the next adjacent flag is resolved are exactly the ranks with the new left digit 0 and new right digit nonzero in each remaining suffix, giving the stated geometric sum after removing its forced separator ranks. Later runs have length at most $Q$, achieved by full rank scans once all columns are resolved. If any column mistake is used, at most $m-1$ row descents and $mQ$ ranks are possible. Hence the sharp maximum is $mQ+H$, degree $D=mQ+H-1$, and leading coefficient $1/D!$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
