# A252820: exact all-width city-distance deficit-two polynomials

**Independently checked answer**

## Original problem

Prove exact positive-index polynomial counts and degrees 2k for all fixed k, confirm native companion polynomials, and resolve the deficit1 formula.

Positive n,k, upper-left 0 nonnegative integer board; each horizontal and vertical forward step raises value by 0 or1; every value within2 of its Manhattan distance from upper left. Native aside asks deficit1 variant.

[A252820 explicit column 1,2 polynomials and degrees 6..14 at k=3..7; A252814–819 signed/polynomial companions.](https://oeis.org/A252820)

## Result

In any maximal strict chain, each entry has one change 0→1 and one 1→2. Read either change type separately from right to left, as required by monotonicity. Let L denote a first change and U a second change. For the t-th U with $t<k$, the coordinate immediately to its left must already have attained 1 to obey the adjacent bound. Hence at least t+1 L’s precede it. The last U requires all k L’s (including the leftmost cell’s own first change). Conversely these conditions ensure every same-cell first change, the horizontal order and the adjacent bound throughout the interleaving. Consequently the words in L and U for maximal chains are precisely primitive Dyck words of semilength k: the running excess of L over U stays positive until the end. Removing the first L and last U is a bijection to all Dyck words of semilength k−1, counted by $C_{k-1}$. This gives the claimed leading coefficient and exact degree, including k=1.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
