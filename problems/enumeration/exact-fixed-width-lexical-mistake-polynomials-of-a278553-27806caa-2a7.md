# Exact fixed-width lexical-mistake polynomials of A278553

**Independently checked answer**

## Original problem

Prove or refute all original explicit coefficient lists A278547, A278548 and A278549, across their complete height range.

All positive heights and the named fixed widths. Alphabet 0 through 3, ascending lex rows and ascending lex columns, exactly 2 failed adjacent comparisons.

[A278553 FORMULA and explicit native columns 1–3](https://oeis.org/A278553)

## Result

Each skeleton has at most $m+1$ strictly increasing runs of at most $q^w$ ranks. To attain their combined maximum, use every rank in order in each run. That uniquely qualifies because each first column difference is already settled in the first complete increasing run and its sign is correct: for adjacent columns the first separating rank first has a 1 in the right one. Every reset supplies one row mistake. Thus the degree is $D=(m+1)q^w-1$ with leading $1/D!$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
