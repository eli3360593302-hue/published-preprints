# The two exceptional degrees in Fantuzzi–Henrion–Kružík–Murali–Weis Remark 2.1

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/the-two-exceptional-degrees-in-fantuzzi-henrion-kru-k-murali-weis-remark-2-1-015b190b-0b1.md)

**Independently checked answer**

## Original problem

For every pair of positive integers m,n with m,n>=2 in the quadratic case d=2, and in the exceptional quartic case (m,n,d)=(2,2,4), does there exist a degree-d polynomial f:R^{m x n}->R that is polyconvex but not SOS polyconvex? Here p:R^{m x n}->R^N maps X to the collection of all its minors, where N=sum_{s=0}^{min{m,n}} binom(m,s)binom(n,s); polyconvex means that f=g o p for some convex g:R^N->R union {+infinity}; and SOS polyconvex means that there is a polynomial map q:R^{m x n}->R^N for which f(X)-f(Y)-<q(Y),p(X)-p(Y)> is a sum-of-squares polynomial in the entries of X and Y.

[Section 2.4, Remark 2.1](https://arxiv.org/abs/2604.11124v1)

## Result

Suppose $F$ of degree at most two is polyconvex. Restrict any convex lift to the affine space where the size-zero minor is 1, then disregard that coordinate. The lift is finite on the convex hull of $M(X)$, so it is finite on a neighborhood of 0. The convex subgradient theorem yields an affine support at $M(0)=0$. For a constant linear combination $\ell(M(X))$ of minors it gives

$$
F(X)-F(0)-\ell(M(X))\ge0\quad\text{for every real }X.
$$

If $\ell$ used a nonzero minor term of degree $k\ge3$, take the largest such $k$. Its sum is a nonzero homogeneous multiaffine polynomial, and hence takes both signs by the same single-entry argument. Evaluating the displayed inequality at $tX$ and taking $t\to+\infty$ for a fixed $X$ of the offending sign is impossible. Thus only size-one and size-two minors occur. The residual is a nonnegative polynomial of degree at most two with value zero at 0, hence its linear part vanishes and it is a positive semidefinite quadratic form $Q$. Thus $F(X)=F(0)+Q(X)+\ell(M(X))$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
