# 27371 · The fixed-deficiency law of the four q-Stirling coefficient families

[Research question card](../../../problems/paths-and-posets/27371-the-fixed-deficiency-law-of-the-four-q-stirling-coefficient-families-2c9407af-620.md)

## Original problem

For every fixed integer d≥1 determine the limiting standardized coefficient distribution, as n→∞, of each S[n,n−d], S_B[n,n−d], c[n,n−d], c_B[n,n−d]. Prove the proposed nonnormal behavior and recover the specified triangular law at d=1.

Use the four unshifted polynomials in the source, normalized by their value at 1 and standardized with their actual positive variance for sufficiently large n. A zero-deficiency polynomial is constant and outside the nondegenerate standardization.

[European Journal of Combinatorics 118 (2024), 103899, p.32 §7.6 after Theorem 7.7; arXiv:2205.14078v1 §7.6 p.40; definitions via §2.1 and Theorem 2.1.](https://users.math.msu.edu/users/bsagan/Papers/Old/qStB-pub.pdf#page=32)

## Result

For every fixed $d\ge1$ and all four original families, the standardized $Y_n$ converges to the standardized sum of $d$ independent random variables with density $p(x)=2(1-x)\boldsymbol1_{[0,1]}(x)$. The limit has support $[-\sqrt{2d},2\sqrt{2d}]$, so is nonnormal, and at $d=1$ it is exactly the triangle proposed in the source. There is also a uniform, unstandardized local limit for all integer coefficient positions, with absolute probability error $O_d(n^{-2})$.

## Proof and verification

Original source is [Sagan and Swanson, *q-Stirling numbers in type B*, European Journal of Combinatorics 118 (2024), 103899, §7.6, printed page 32](https://users.math.msu.edu/users/bsagan/Papers/Old/qStB-pub.pdf#page=32), specifically the fixed-deficiency discussion after Theorem 7.7. The [preprint §7.6](https://arxiv.org/pdf/2205.14078v1#page=41) uses the same four unshifted polynomials and gives the same candidate at deficiency one. Fix a positive integer \(d\) and put \(k=n-d\). For each polynomial \(P_n\) in \(\{c[n,k],c_B[n,k],S[n,k],S_B[n,k]\}\), let
\(\Pr(Y_n=j)=[q^j]P_n(q)/P_n(1)\).

**Scope.** For every fixed \(d\ge1\) and all four original families, the standardized \(Y_n\) converges to the standardized sum of \(d\) independent random variables with density \(p(x)=2(1-x)\boldsymbol1_{[0,1]}(x)\). The limit has support \([-\sqrt{2d},2\sqrt{2d}]\), so is nonnormal, and at \(d=1\) it is exactly the triangle proposed in the source. There is also a uniform, unstandardized local limit for all integer coefficient positions, with absolute probability error \(O_d(n^{-2})\).

## 1. Exact four-family input

For \(w\in\mathbb Z_{>0}\), write \([w]_q=1+q+\cdots+q^{w-1}\). By [§2.1 and Theorem 2.1 of the preprint](https://arxiv.org/pdf/2205.14078v1#page=8), \(P_n\) is \(e_d\) or \(h_d\) in the variables \([w_1]_q,\ldots,[w_M]_q\), with \(w_i=\lambda i+\nu\). The precise parameters are

| Polynomial | Symmetric function | \(M\) | \(\lambda\) | \(\nu\) |
|---|---|---:|---:|---:|
| \(c[n,n-d]\) | \(e_d\) | \(n-1\) | \(1\) | \(0\) |
| \(c_B[n,n-d]\) | \(e_d\) | \(n\) | \(2\) | \(-1\) |
| \(S[n,n-d]\) | \(h_d\) | \(n-d\) | \(1\) | \(0\) |
| \(S_B[n,n-d]\) | \(h_d\) | \(n-d+1\) | \(2\) | \(-1\) |

For fixed \(d\) these all have \(M\to\infty\), and the polynomials are nonzero for sufficiently large \(n\). Define \(L=\lambda M\) and \(Z=\sum_{i=1}^M w_i=\lambda M^2/2+O(M)\). The zero-deficiency polynomial is one and has variance zero. It requires no standardization.

## 2. Remove repeated indices with pointwise control

Let \(A(q)=(\sum_{i=1}^M[w_i]_q)^d\). Its terms count ordered marked indices \(((i_1,u_1),\ldots,(i_d,u_d))\), where \(0\le u_j<w_{i_j}\), with degree \(\sum_j u_j\). Each unit of mass in \(A(q)/A(1)\) is produced by drawing \(d\) independent cells \((i,u)\) uniformly from the \(Z\) available cells. Write \(A=A_0+A_{\rm rep}\) by splitting on whether the indices \(i_j\) are all distinct.

For each fixed pair of slots constrained to share the same index \(i\), the total count is \(w_i^2 Z^{d-2}\). For a fixed sum \(j\), after choosing the other slots, there are at most \(w_i\) choices for the two remaining marks with that sum, since the first of the two marks determines the second. A union bound therefore gives, when \(d\ge2\),
\[
 A_{\rm rep}(1)\le\binom d2 Z^{d-2}\sum_i w_i^2=O_d(Z^d/M),
\qquad
 [q^j]A_{\rm rep}\le\binom d2 Z^{d-1}
\tag{1}
\]
uniformly in \(j\). For \(d=1\) the repeated part is zero. The whole ordered count at a fixed \(j\) is at most \(M Z^{d-1}\), since the other slots and the first index determine the first mark.

The distinct marked configurations contribute \(A_0/d!\) to each symmetric function. Indeed, sorting by the indices selects one order, and when the indices differ all the \(d!\) orders are distinct. The additional terms in \(h_d\) use nondecreasing indices with repetitions, and form a subset of the ordered repeated marked arrangements, even when equal indices carry different marks. This gives a coefficientwise bound by \(A_{\rm rep}\) for the additional part. Both for \(e_d\) and \(h_d\), (1) gives
\[
P_n(1)=Z^d/d!+O_d(Z^d/M),\qquad
[q^j]P_n=\frac{[q^j]A}{d!}+O_d(Z^{d-1}).
\tag{2}
\]
Combining the two estimates, \(Z=\Theta(M^2)\), and the bound \([q^j]A/Z^d\le M/Z=O(M^{-1})\), gives
\[
\sup_{j\in\mathbb Z}\left|\Pr(Y_n=j)-[q^j]A/Z^d\right|
=O_d(M^{-2}).
\tag{3}
\]
The probability error has two contributions, the change in the numerator divided by the true normalizer and the \(O_d(M^{-1})\) relative change in the normalization times an \(O(M^{-1})\) point mass.

## 3. Uniform local limit of the ordered sample

Let \(\pi_j=Z^{-1}\#\{i:w_i>j\}\) for integer \(j\ge0\), and set \(\pi_j=0\) for negative \(j\). This is the distribution of the mark in one uniformly selected cell. For \(0\le j\le L\) the displayed cardinality is \(M(1-j/L)+O(1)\), with an absolute error bound for both arithmetic progressions in the table. Both sides vanish for integer \(j>L\). It follows that
\[
\sup_{j\in\mathbb Z}|L\pi_j-p(j/L)|=O(M^{-1}).
\tag{4}
\]
The ordered \(d\)-mark law is \(\pi^{*d}\).

Write \(f_a=p^{*a}\) for \(a\ge1\). Each \(f_a\) is bounded with \(\|f_a\|_\infty\le\|p\|_\infty=2\), and is of bounded variation with \(\operatorname{Var}(f_a)\le\operatorname{Var}(p)\), by convolution with a probability density. These inequalities follow by integration for each difference along an arbitrary finite partition, then taking the supremum. For \(a=1\) take the displayed representative at the endpoint zero, and for \(a\ge2\) use the convolution itself. The product \(x\mapsto p(x)f_a(j/L-x)\) has uniformly bounded variation by the product rule for variation, with a bound independent of \(j,L\). Its Riemann sum on the grid of spacing \(1/L\) differs from its integral by at most its variation divided by \(L\): bound each summand's cell error by the oscillation on that cell times its length and sum. Starting from (4), assume the uniform \(O_a(M^{-1})\) local error for \(a\). In \(L(\pi * \pi^{*a})_j\), replacing \(L\pi^{*a}_{j-i}\) by \(f_a((j-i)/L)\) spends this same error because \(\sum_i\pi_i=1\). Then use (4) to replace \(\pi_i\) by \(p(i/L)/L\). Only \(O(M)\) indices have either factor nonzero, and \(f_a\) is uniformly bounded, so the replacement costs \(O(M^{-1})\). The preceding Riemann sum estimate pays the return to \(f_{a+1}(j/L)\). Thus (3) gives, for all four original families,
\[
\sup_{j\in\mathbb Z}\left|L\,\Pr(Y_n=j)-f_d(j/L)\right|=O_d(M^{-1}).
\tag{5}
\]
This also supplies an explicit limiting law via ordinary convolution. An equivalent moment generating function for the unstandardized limit is \(\left(2(e^t-1-t)/t^2\right)^d\), interpreted continuously at \(t=0\).

## 4. Return to the actual standardization

By bounded support in \([0,d]\) after dividing by \(L\), the convergence in (5) gives weak convergence and convergence of the two first moments to those of \(f_d\). One can also obtain the errors \(O_d(M^{-1})\) for those normalized moments by applying the same Riemann sum bound to \(x f_d(x)\) and \(x^2 f_d(x)\) on \([0,d]\). A single summand has mean \(1/3\) and variance \(1/18\). In particular,
\[
 {\mathbb E}(Y_n)/L=d/3+O_d(M^{-1}),\qquad
 \operatorname{Var}(Y_n)/L^2=d/18+O_d(M^{-1}).
\]
The positive limiting variance justifies standardization by the original distribution's true moments. The resulting limit is \((X_1+\cdots+X_d-d/3)/\sqrt{d/18}\) for independent \(X_i\) with density \(p\). Its support is the stated finite interval, with nonempty interior. At \(d=1\), substituting \(x=1/3+z/(3\sqrt2)\) into \(p(x)/(3\sqrt2)\) gives \((2\sqrt2-z)/9\) on \([-\sqrt2,2\sqrt2]\), including the source's scale.

This settles the fixed-deficiency direction and identifies its local coefficient profile. It uses the symmetric-function expressions of the source. The previously resolved Conjecture 7.8 has the different hypothesis \(k/n\to\alpha\in(0,1)\), whereas here \(k/n\to1\) with fixed \(d\). Fixed absolute \(k\) for the first kind, growing deficiency, and coefficient log-concavity are separate questions.
