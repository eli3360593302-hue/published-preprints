# 27371 · The fixed-deficiency law of the four q-Stirling coefficient families

[Read the full proof](../../proof-notes/2026-12-01/paths-and-posets/27371-the-fixed-deficiency-law-of-the-four-q-stirling-coefficient-families-2c9407af-620.md)

**Independently checked answer**

## Original problem

For every fixed integer d≥1 determine the limiting standardized coefficient distribution, as n→∞, of each S[n,n−d], S_B[n,n−d], c[n,n−d], c_B[n,n−d]. Prove the proposed nonnormal behavior and recover the specified triangular law at d=1.

Use the four unshifted polynomials in the source, normalized by their value at 1 and standardized with their actual positive variance for sufficiently large n. A zero-deficiency polynomial is constant and outside the nondegenerate standardization.

[European Journal of Combinatorics 118 (2024), 103899, p.32 §7.6 after Theorem 7.7; arXiv:2205.14078v1 §7.6 p.40; definitions via §2.1 and Theorem 2.1.](https://users.math.msu.edu/users/bsagan/Papers/Old/qStB-pub.pdf#page=32)

## Result

For every fixed $d\ge1$ and all four original families, the standardized $Y_n$ converges to the standardized sum of $d$ independent random variables with density $p(x)=2(1-x)\boldsymbol1_{[0,1]}(x)$. The limit has support $[-\sqrt{2d},2\sqrt{2d}]$, so is nonnormal, and at $d=1$ it is exactly the triangle proposed in the source. There is also a uniform, unstandardized local limit for all integer coefficient positions, with absolute probability error $O_d(n^{-2})$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
