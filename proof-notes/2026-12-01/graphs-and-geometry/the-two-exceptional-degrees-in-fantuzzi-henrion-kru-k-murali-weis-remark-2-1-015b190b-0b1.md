# The two exceptional degrees in Fantuzzi–Henrion–Kružík–Murali–Weis Remark 2.1

[Research question card](../../../problems/graphs-and-geometry/the-two-exceptional-degrees-in-fantuzzi-henrion-kru-k-murali-weis-remark-2-1-015b190b-0b1.md)

## Original problem

For every pair of positive integers m,n with m,n>=2 in the quadratic case d=2, and in the exceptional quartic case (m,n,d)=(2,2,4), does there exist a degree-d polynomial f:R^{m x n}->R that is polyconvex but not SOS polyconvex? Here p:R^{m x n}->R^N maps X to the collection of all its minors, where N=sum_{s=0}^{min{m,n}} binom(m,s)binom(n,s); polyconvex means that f=g o p for some convex g:R^N->R union {+infinity}; and SOS polyconvex means that there is a polynomial map q:R^{m x n}->R^N for which f(X)-f(Y)-<q(Y),p(X)-p(Y)> is a sum-of-squares polynomial in the entries of X and Y.

[Section 2.4, Remark 2.1](https://arxiv.org/abs/2604.11124v1)

## Result

Suppose $F$ of degree at most two is polyconvex. Restrict any convex lift to the affine space where the size-zero minor is 1, then disregard that coordinate. The lift is finite on the convex hull of $M(X)$, so it is finite on a neighborhood of 0. The convex subgradient theorem yields an affine support at $M(0)=0$. For a constant linear combination $\ell(M(X))$ of minors it gives

$$
F(X)-F(0)-\ell(M(X))\ge0\quad\text{for every real }X.
$$

If $\ell$ used a nonzero minor term of degree $k\ge3$, take the largest such $k$. Its sum is a nonzero homogeneous multiaffine polynomial, and hence takes both signs by the same single-entry argument. Evaluating the displayed inequality at $tX$ and taking $t\to+\infty$ for a fixed $X$ of the offending sign is impossible. Thus only size-one and size-two minors occur. The residual is a nonnegative polynomial of degree at most two with value zero at 0, hence its linear part vanishes and it is a positive semidefinite quadratic form $Q$. Thus $F(X)=F(0)+Q(X)+\ell(M(X))$.

## Proof and verification

Exact original: G. Fantuzzi, D. Henrion, M. Kružík, A. Murali and S. Weis, *Polyconvexity with Moments and Sums of Squares*, arXiv:2604.11124v1, §2.4 Remark 2.1, with Definitions 2.3 and 2.4. The question distinguishes ordinary polyconvexity from the first-order SOS-polyconvexity condition, and asks about quadratic polynomials in every matrix size \(m,n\ge2\) and polynomials of degree four on real \(2\times2\) matrices. In the quadratic case the classes coincide; in the \(2\times2\) quartic case there is a gap. The original degree condition is polynomial degree and permits inhomogeneous examples. The two branches of this single published remark are both answered.

## The quartic gap

Let \(h(z_1,z_2,z_3,z_4)\) be the explicit quartic form in Ahmadi and Parrilo, arXiv:1111.4587v2, Eq. (17), and set \(p(z_1,z_2,z_3)=h(z_1,z_2,z_3,1)\), exactly Eq. (18). Theorem 5.9 of that paper, SIAM J. Optim. 23 (2013), 811–833, DOI 10.1137/110856010, establishes that \(p\) is convex but is not SOS-convex. This means, by their Theorem 3.1, that the polynomial
\[
 D_p(\zeta,\eta)=p(\zeta)-p(\eta)-\nabla p(\eta)\cdot(\zeta-\eta)
\]
is not a sum of squares in \((\zeta,\eta)\).

On \(2\times2\) matrices define the explicit polynomial
\[
 F(X)=h(X_{11},X_{12},X_{21},1).
\]
It has degree four (its \(X_{11}^4\) coefficient is 1671) and is convex as a pullback by a linear projection, hence polyconvex: take the convex function on minor coordinates that applies \(p\) to the first three indicated entries and ignores the others.

Suppose there were a certificate for SOS-polyconvexity in Definition 2.4. The size-zero minor has constant value 1 and disappears from the difference. The certificate would have the form
\[
 P(X,Y)=F(X)-F(Y)-A(Y):(X-Y)-b(Y)(\det X-\det Y),
\]
where \(A\) and \(b\) are polynomial, and \(P\) is globally a sum of squares. In particular for each real \(Y\), \(P(\,\cdot\,,Y)\ge0\) and \(P(Y,Y)=0\). Differentiating in \(X\) at its minimum gives
\(A(Y)=\nabla F(Y)-b(Y)\nabla\det(Y)\).
The exact two-dimensional identity
\(\det(Y+Z)-\det Y-\nabla\det(Y):Z=\det Z\)
therefore reduces the certificate to
\[
 P(Y+Z,Y)=D_F(Y+Z,Y)-b(Y)(Z_{11}Z_{22}-Z_{12}Z_{21}).
\]
The Bregman polynomial \(D_F(Y+Z,Y)\) is independent of \(Z_{22}\). For each \(Y\), choose \(Z_{11}=1\) and \(Z_{12}=Z_{21}=0\). As \(Z_{22}\) varies over the whole real line, the displayed expression is a fixed number minus \(b(Y)Z_{22}\). Nonnegativity forces \(b(Y)=0\). Since this applies to every \(Y\), the whole certificate must equal \(D_F\). Substituting \(X_{22}=Y_{22}=0\) into an SOS decomposition of \(D_F\) would be an SOS decomposition of \(D_p\), contradicting the cited theorem. This supplies the original-size and original-degree witness.

## Quadratic equality in every matrix size

Let \(M(X)\) list all nonconstant minors, with the entries included. The origin belongs to the interior of \(\operatorname{conv}\{M(X):X\in\mathbb R^{m\times n}\}\). To see this, a nonzero linear functional of the minor coordinates yields a nonzero multiaffine polynomial in the matrix entries with zero constant term. Distinct minors of any size have distinct row-and-column index data, so an individual permutation monomial from one cannot occur in another, and the minor polynomials are linearly independent. The resulting polynomial depends on at least one scalar entry; specializing all other entries so its coefficient there is nonzero gives an affine function with values of both signs. This rules out every nonzero supporting functional at the origin by finite-dimensional convex separation, including the lower-dimensional convex-hull case.

Suppose \(F\) of degree at most two is polyconvex. Restrict any convex lift to the affine space where the size-zero minor is 1, then disregard that coordinate. The lift is finite on the convex hull of \(M(X)\), so it is finite on a neighborhood of 0. The convex subgradient theorem yields an affine support at \(M(0)=0\). For a constant linear combination \(\ell(M(X))\) of minors it gives
\[
 F(X)-F(0)-\ell(M(X))\ge0\quad\text{for every real }X.
\]
If \(\ell\) used a nonzero minor term of degree \(k\ge3\), take the largest such \(k\). Its sum is a nonzero homogeneous multiaffine polynomial, and hence takes both signs by the same single-entry argument. Evaluating the displayed inequality at \(tX\) and taking \(t\to+\infty\) for a fixed \(X\) of the offending sign is impossible. Thus only size-one and size-two minors occur. The residual is a nonnegative polynomial of degree at most two with value zero at 0, hence its linear part vanishes and it is a positive semidefinite quadratic form \(Q\). Thus \(F(X)=F(0)+Q(X)+\ell(M(X))\).

Take the minor coordinates of the certificate map \(q(Y)\) to be the constant coefficients of \(\ell\), adding \(\nabla Q(Y)\) to the entry coordinates. The certificate polynomial is now \(D_Q(X,Y)=Q(X-Y)\), a sum of squares of linear polynomials by positive semidefiniteness. Conversely any SOS-polyconvex polynomial is polyconvex: the supremum over \(Y\) of the affine functions \(F(Y)+q(Y)\cdot(M-M(Y))\) is convex in the minor coordinates and equals \(F\) on their image by the inequality and the choice \(Y=X\). The quadratic decomposition used here is classical in the calculus of variations, compare Dacorogna, *Direct Methods in the Calculus of Variations*, Theorem 5.25, and the distinction between classical and symmetric quadratic polyconvexity in arXiv:1806.06434 / Arch. Ration. Mech. Anal. DOI 10.1007/s00205-019-01395-4. It is included to settle the entire remark and is not a novelty claim for the quadratic decomposition.

## Closest direct evidence

The original source already treats large-degree or large single-column dimensions by carrying an SOS-convexity obstruction on the first column (Theorem 2.3), and Theorem 2.4 gives a \(2\times2\) quartic in the opposite, weaker gap between the two SOS notions. Theorem 2.3 does not apply to the three entries in two columns used here. The added proof step is to force the determinant coefficient to vanish by varying the missing fourth entry with a nonzero cofactor in the same displacement. Ahmadi–Parrilo establish the scalar-coordinate quartic obstruction used as input. They impose no matrix-minor certificate and do not supply this elimination.

The author's Murali presentation *Sums-of-squares Polyconvexity* (https://cs2026.sciencesconf.org/702989/document and the FAU/Deusto seminar record) repeats the two notions and proves existence in general, with no \(2\times2\) degree-four witness for failure of the first-order SOS condition. aiXiv:2609.02616 is an index copy of the same April arXiv v1, without a separate proof. The author LAAS publication page lists the arXiv source. GitHub native code, repository, issue, PR and commit searches produced citations in a nonlinear-elasticity feasibility note and a different source on moment faces, without the exceptional quartic comparison. Searches by title, identifier, equivalent first-order and lifted terminology, public preprint indices and Lean found no verified same-scope answer as of 2026-12-01.
