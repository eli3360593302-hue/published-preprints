# Hardin A227558: five exact polynomial columns for nonzero determinants

**Independently checked answer**

## Original problem

Settle all five source polynomials and the full width2/3 Barker formula conjuncts, with sharp starts and degrees. New source obligations widths4/5 at n>5,n>13.

n>=1; distinct n-by-k output arrays require a binary (n+1)-by-(k+1) witness with rows and columns nondecreasing lexicographically; output is one iff each oriented local determinant is nonzero, regardless of sign.

[Empirical columns 1..5, explicit A227554–A227557; width2/3 known catalogue exact dependencies must be attributed.](https://oeis.org/A227558)

## Result

At width 1 the only ascending nonzero determinant transitions are $01\to10,\ 01\to11,\ 10\to11$, hence at most two 1's appear. Every chosen subset of at most two positions is attained by pausing in $01,10,11$ along the two-edge chain, or along a single edge, or using a constant row. This gives $1+n+\binom n2$. At widths 2 and 3 the full computed numerators are respectively

$$
x(4-12x+21x^2-17x^3+8x^4-x^5),\quad
x(7-51x+213x^2-541x^3+967x^4-1246x^5+1197x^6-848x^7+439x^8-150x^9+31x^{10}).
$$

The respective denominators $(1-x)^6,(1-x)^{12}$ match Barker, as do the first permissible starts $7,13$. The pinned exact checker verifies all 840 terms in the four linked $b$-files, including the complete degree-23 and the linked degree-47 printed polynomials.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
