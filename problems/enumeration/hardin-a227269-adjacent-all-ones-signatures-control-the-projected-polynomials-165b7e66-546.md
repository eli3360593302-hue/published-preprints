# Hardin A227269: adjacent all-ones signatures control the projected polynomials

**Independently checked answer**

## Original problem

Prove native five empirical polynomials, their sharp starts, and exact at-width Barker generating functions, with general degree and leading coefficient if possible.

Distinct n×k projected masks of binary ordered witnesses, marking subblocks of sum at most three.

[Native k1..5; A227265/A227266 Barker; A227267/A227268 exact degree-19/39 polynomials.](https://oeis.org/A227269)

## Result

Let $R_*$ be the number of successive constant runs of $h$ in the full increasing list of all $2^{k+1}$ rows. A sorted witness is a subsequence of that rank list with positive repetitions. Its sequence of hold groups, after merging equal neighbors, has at most $R_*$ groups; achieving $R_*$ forces it to meet every full run and therefore to have exactly the same hold sequence. In that case every bridge is fixed and arbitrary nonnegative effective hold lengths summing to $n-(R_*-1)$ determine the image. So there are at most $\binom n{R_*-1}$ such images. All witnesses with fewer groups have at most $R_*-1$ effective variables and come from finitely many rank skeletons at fixed $k$, contributing $O_k(n^{R_*-2})$ images. For the matching lower coefficient, take every rank, in order, each with multiplicity at least three. This respects the columns because the first unequal row for adjacent columns is the power of two with a 1 in the right column. Grouping within equal hold runs yields all effective lengths beyond fixed lower bounds. Consecutive groups have different masks, so their length-at-least-two holds are recoverable as the successive maximal constant runs of length at least two. A bridge may be absorbed by one adjacent run or occurs as an isolated symbol, and this is determined by the fixed run masks. The effective hold length vector is therefore recoverable. The lower count has leading $n^{R_*-1}/(R_*-1)!$, matching the upper bound.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
