# Minimum common alphabet for multidimensional permutation cycles

**Independently checked answer**

## Original problem

Determine the smallest number of ordered scalar letters needed to realize a universal cycle of multidimensional permutations, with a common letter set for its d−1 rows.

d≥2; n≥2 (the n=1 convention can be handled separately); all (n!)^(d−1) possible independent row rank choices in cyclic width n exactly once, as in §2. Rows may repeat letters at distances not constrained by a valid window.

[§3 concluding paragraph, printed pp319–320, accepted physical p10, arXiv physical p16](https://pure.strath.ac.uk/ws/portalfiles/portal/238888168/Kitaev-Qiu-DAM-2024-On-a-family-of-universal-cycles-for-multi-dimensional-permutations.pdf#page=10)

## Result

Write $h(n,d)$ for the minimum. The original Theorem 2.6 constructs a cycle with $N$ columns and at most $N$ labels in each row. Therefore $C_{n,r}(N)>0$. The counts are nondecreasing in $a$ by the inclusion $[a]\subseteq[a+1]$. With the exact values from (1), the following finite expression gives the answer with no existence oracle:

$$
\boxed{\displaystyle h(n,d)=n+\sum_{a=n}^{N-1}
       \left\lfloor\frac1{1+C_{n,r}(a)}\right\rfloor.}          \tag{2}
$$

The sum counts precisely the smaller alphabet sizes that fail. It is also possible to locate the first nonzero using binary search, by monotonicity. At a tested $a$, the matrix dimension is $V=((a)_{n-1})^r$, and (1) can use $O(2^N(V^3\log N+V(a-n+1)^r))$ integer arithmetic operations. The second summand constructs sparse edge lists and the first uses dense powering; a sparse exact implementation is also possible. This gives an explicit finite coefficient test and a distinct exponential base from checking all $a^{rN}$ words. It is particularly direct for small candidate alphabet caps. The formula does not require enumerating or materializing all pattern-order cycles.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
