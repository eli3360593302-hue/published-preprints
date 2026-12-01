# A super Daugavet point in an equivalent norm on real ℓ₁

[Research question card](../../../problems/graphs-and-geometry/a-super-daugavet-point-in-an-equivalent-norm-on-real-fbf09abf-076.md)

## Original problem

Does real ℓ₁ admit an equivalent norm whose unit sphere contains a super Daugavet point?

Real scalars; super Daugavet point = Daugavet condition over relatively weakly open subsets.

[Question 4.17; thesis Question 4.2, p.111](https://doi.org/10.1016/j.jfa.2024.110421)

## Result

An equivalent norm on real ℓ₁ with a point $x$ in its unit sphere such that every nonempty relatively weakly open subset of its closed unit ball contains a $y$ with $\|x-y\|=2$. This answers the existential question affirmatively, with the distance attained in each such set.

## Proof and verification

Haller, Langemets, Perreau and Veeorg, *Unconditional bases and Daugavet renormings*, J. Funct. Anal. 286 (2024), 110421, [DOI](https://doi.org/10.1016/j.jfa.2024.110421), [author version, Question 4.17](https://arxiv.org/html/2303.07037#S4), also [Veeorg, thesis, Question 4.2, printed p. 111](https://dspace.ut.ee/server/api/core/bitstreams/a5767c39-cc5a-4a49-9af9-61542cd9b95a/content#page=111).

Scope: An equivalent norm on real ℓ₁ with a point \(x\) in its unit sphere such that every nonempty relatively weakly open subset of its closed unit ball contains a \(y\) with \(\|x-y\|=2\). This answers the existential question affirmatively, with the distance attained in each such set.

## Asymmetric functions from finite sign cubes

For \(n\ge1\), let \(\Omega_n=\{-1,1\}^n\) with uniform probability, \(E_n=L^1(\Omega_n;\mathbb R)\) and \(r_{nj}(\omega)=\omega_j\) for \(1\le j\le n\). Write
\[
C_n=\left\{\sum_{j=1}^n b_jr_{nj}:b_j\ge0\right\},\qquad
A_n(z)=\inf_{c\in C_n}\|z+c\|_1.
\]
Distance to the convex cone \(-C_n\) is nonnegative and sublinear, and \(A_n(z)\le\|z\|_1\). Also
\[
A_n(-r_{nj})=0,\qquad A_n(r_{nj})=1 .
\tag{1}
\]
For the second identity, \(\|r_{nj}+c\|_1\ge\mathbb E[r_{nj}(r_{nj}+c)]=1+b_j\) by orthogonality and \(|r_{nj}|=1\); \(c=0\) gives the opposite bound.

For \(u=\sum b_jr_{nj}\), \(v=\sum d_jr_{nj}\) in \(C_n\), the coefficient vectors \(b,d\) are nonnegative. Independence of the signs gives
\(\|\sum a_jr_{nj}\|_2^2=\sum a_j^2\) and
\(\|\sum a_jr_{nj}\|_4^4
=3(\sum a_j^2)^2-2\sum a_j^4\).
Hölder interpolation \(\|S\|_2^3\le\|S\|_1\|S\|_4^2\) implies
\(\|\sum a_jr_{nj}\|_1\ge\|a\|_2/\sqrt{3}\). Consequently
\[
\|u\|_1+\|v\|_1
\le\|b\|_2+\|d\|_2
\le\sqrt2\|b+d\|_2
\le\sqrt6\|u+v\|_1.
\tag{2}
\]
For an arbitrary \(z\in E_n\) choose \(u,v\in C_n\) approximating \(A_n(z)=\inf_u\|z+u\|_1\) and \(A_n(-z)=\inf_v\|z-v\|_1\). Since \(\|u+v\|_1\le\|z+u\|_1+\|z-v\|_1\), the triangle inequality and (2) give
\[
\|z\|_1\le (1+\sqrt6)\bigl(\|z+u\|_1+\|z-v\|_1\bigr).
\]
Taking the infima bounds \(\|z\|_1\) by \((1+\sqrt6)(A_n(z)+A_n(-z))\), uniformly in the block size.

## The norm and the weak perturbation

Put \(E=(\bigoplus_{n\ge1}E_n)_{\ell_1}\) and \(A(z)=\sum_n A_n(z_n)\). The weighted coordinate identification \(z_n(\omega)\mapsto 2^{-n}z_n(\omega)\) is an isometry between the original \(E\) and \(\ell_1\) on the countable disjoint union of the \(\Omega_n\). On \(X=\mathbb R\oplus E\) define
\[
N(t,z)=\max\{\,|t|,\ A(z)-t,\ A(-z)+t\,\}.
\tag{3}
\]
Each expression under the maximum is sublinear and the maximum is invariant under \((t,z)\mapsto(-t,-z)\). It controls \(|t|\) and \(\tfrac12(A(z)+A(-z))\), so the preceding uniform estimate yields
\[
|t|+\|z\|_E\le(3+2\sqrt6)N(t,z),\qquad
N(t,z)\le |t|+\|z\|_E .
\]
Thus (3) is an equivalent norm on real \(\ell_1\). It gives \(N(x)=1\) for \(x=(1,0)\).

Fix finitely many real weak test functionals \(F_1,\ldots,F_m\in X^*\). On \(E_n\) each is represented by a function \(g_{in}\) on \(\Omega_n\) under the probability pairing. Because the norms are equivalent, it satisfies \(\|g_{in}\|_\infty\le M_i\) uniformly in \(n\), where \(M_i\) is the operator norm of \(F_i\) in the original sum norm. Bessel's inequality gives
\[
\sum_{j=1}^n\sum_{i=1}^m|\mathbb E[g_{in} r_{nj}]|^2
\le \sum_{i=1}^m \|g_{in}\|_2^2
\le \sum_{i=1}^m M_i^2 .
\tag{4}
\]
Choose in each block an index \(j(n)\) whose sum over \(i\) is at most \(n^{-1}\sum_i M_i^2\). Thus the chosen unit coordinate characters in arbitrarily late blocks are arbitrarily small under the given **finite collection** of tests. The choice depends on the collection.

Let \(W\) be any nonempty relatively weakly open subset of \(B_N\). It contains a point \(y=(t,z)\) with \(z\) supported in finitely many blocks: truncate the block vector of any point in \(W\), keeping \(t\) fixed. Truncations remain in \(B_N\) by nonnegativity of \(A_n(\pm z_n)\) and converge in norm. Around this \(y\) take a weak neighborhood determined by finitely many \(F_i\) and a common positive tolerance whose intersection with \(B_N\) lies in \(W\).

Given \(y\), set \(s=1+t-A(z)\). Then \(0\le s\le2\). In a late block past the support of \(z\) let \(h\) be \(s r_{n,j(n)}\) in that block, zero elsewhere. By (1) and the disjoint blocks,
\[
A(z+h)=A(z)+s=1+t,\qquad
A(-z-h)=A(-z).
\]
Hence \(y'=(t,z+h)\) is in \(B_N\) by (3). The evaluations of \((0,h)\) are bounded by \(2(\sum_i M_i^2/n)^{1/2}\) by (4), so \(n\) can be chosen with \(y'\in W\). Finally the third term in (3) applied to \(x-y'=(1-t,-z-h)\) equals
\[
A(z+h)+1-t=2.
\]
The triangle inequality bounds the distance by \(2\), giving \(N(x-y')=2\). The same argument includes \(s=0\) without perturbation and includes the entire ball. This proves the asserted super Daugavet property.

## Source comparison

The author's Theorem 4.2 uses a weakly null unconditional Schauder basis. Corollary 4.15 and Abrahamsen et al., [JLMS 109 (2024), e12913, Theorem 2.1 and Remark 4.3(a)](https://arxiv.org/html/2303.00511#S4), give an ordinary Daugavet point on a space isomorphic to real ℓ₁ and leave the super point issue open. The sign-cube substitution handles weak tests on ℓ₁ as finite collections; Schur's theorem excludes a weakly null unit sequence. Langemets et al., [arXiv:2504.07631v2 and 2026 published Example 4.4(2)](https://doi.org/10.1017/S0013091525101168), give super alternative Daugavet points in standard ℓ₁, allowing the distance sign to vary, while (3) fixes the sign. The original published/author versions, the Veeorg thesis and institutional listings, Langemets's author publications, arXiv/HAL, indexed GitHub/Lean and GitHub public commit, issue/PR and repository searches (exact arXiv ID and phrase) were checked for the named target or equivalent formulations. Native unauthenticated code search returned 401; indexed code/formal searches disclosed no exact solution. No full-range prior was identified in these checks.
