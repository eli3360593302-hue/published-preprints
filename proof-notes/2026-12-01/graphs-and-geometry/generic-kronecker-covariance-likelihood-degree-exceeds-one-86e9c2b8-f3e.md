# Generic Kronecker covariance likelihood degree exceeds one

[Research question card](../../../problems/graphs-and-geometry/generic-kronecker-covariance-likelihood-degree-exceeds-one-86e9c2b8-f3e.md)

## Original problem

Fix integers m_2 >= 2, k > 1, and n >= m_2 k - 1, and set m_1 = n m_2 - k. For data Y_1,...,Y_n in R^(m_1 x m_2) from the mean-zero Kronecker covariance model vec(Y_i) ~ N(0,Sigma_2 tensor-product Sigma_1), let K_j = Sigma_j^(-1) and consider the score equations of the Kronecker log-likelihood L(K_2 tensor-product K_1) = n m_2 log det(K_1) + n m_1 log det(K_2) - tr(sum_{i=1}^n K_1 Y_i K_2 Y_i^T), complexified and counted modulo the scaling (K_2,K_1) -> (cK_2,c^(-1)K_1). An explicit data set in this regime has multiple but finitely many complex solutions. Prove that there is a proper algebraic variety V in (R^(m_1 x m_2))^n such that, for every data set outside V, the score equations have finitely many projective complex solutions and more than one of them; equivalently, prove that the Kronecker model's ML degree, defined as the generic number of such solutions, is greater than one.

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 5, Conclusion and Open Questions; quote: "While Proposition 4.4 only makes a statement about ML multiplicity we hypothesize that this proposition also shows that the ML degree is larger than one."](https://arxiv.org/abs/2401.08280)

## Result

Every integer $m=m_2\ge 2,\ k\ge2,\ n\ge mk-1,\ m_1=nm-k$. For real data outside a proper algebraic subset, the complex score equations on invertible symmetric precision factors, modulo reciprocal scalar multiplication, have a finite set of strictly more than one solutions.

## Proof and verification

**Scope.** Every integer \(m=m_2\ge 2,\ k\ge2,\ n\ge mk-1,\ m_1=nm-k\). For real data outside a proper algebraic subset, the complex score equations on invertible symmetric precision factors, modulo reciprocal scalar multiplication, have a finite set of strictly more than one solutions.

## Original target and nearest known result

Drton, Grosdos and McCormack, *Rational Maximum Likelihood Estimators of Kronecker Covariance Matrices*, Algebraic Statistics 15 (2024), 145–164, DOI [10.2140/astat.2024.15.145](https://doi.org/10.2140/astat.2024.15.145), author full text [arXiv:2401.08280v2 §5, paragraph following Proposition 4.4](https://arxiv.org/html/2401.08280v2#S5). Their Proposition 4.4 addresses special-data multiplicity and their §5 explicitly asks for the generic-degree lift under its dimension and sample hypotheses. §4 Lemma 4.1, equations (4.1)–(4.3), give the complementary likelihood representation. The proof of Proposition 4.4 uses a positive definite block Gram matrix, but at the endpoint \(n=mk-1\) such a matrix has rank greater than the number of Gram rows. Here the polarisation kernel removes exactly that deficit while leaving the likelihood unchanged. The source's numerical table for \(m=2\), the related determinant-likelihood methods of Coons–Marigliano–Ruddy (arXiv:1909.04553) and the real uniqueness results of Drton–Kuriki–Hoff (arXiv:2003.06024) do not give the generic complex degree result here. The 2026 BLMS successor on graphical models (DOI 10.1112/blms.70507) is for different Gaussian models. Exact-source/DOI and equivalent-contract searches through the author listings (Grosdos/TUM), journals, arXiv, GitHub/Lean, MathDB, clawrXiv, Hexagon and an alphaXiv mirror produced no same-scope successor by the time of this freeze.

Quantifiers most easy to lose are the one-unit rank deficit at \(n=mk-1\), complex as distinct from positive definite critical points, and finiteness in the open invertible-factor locus. The first test was to put two trace functionals on a diagonal linear contraction and check the two stationary roots in the full symmetric Hessian.

## 1. Complementary likelihood

Work over \(\mathbb C\) and later pull back to real data. Let \(Y=[Y_1|\cdots|Y_n]\) be \(m_1\times nm\) of full row rank and let \(D\) be any \(nm\times k\) full-column-rank matrix spanning its kernel. Write \(D=(D_1^{\top},\ldots,D_n^{\top})^{\top}\), with each \(D_i\) of size \(m\times k\). Write \(\Sigma=K_2^{-1}\) and \(T_D(H)=\sum_i D_i^{\top}H D_i\). Given invertible \(\Sigma\), the score in \(K_1\) forces
\[
K_1=nm\bigl(Y(I_n\otimes K_2)Y^\top\bigr)^{-1}.
\]
For the invertibility and residual score choose any \(Z\) such that \(G=[Y;Z]\) is invertible and \(ZD=I_k\). Such \(Z\) exists since the \(D\) columns form the kernel of \(Y\). For \(B=I_n\otimes K_2\), the bottom-right block of \((GBG^\top)^{-1}\) is \(D^\top B^{-1}D=T_D(\Sigma)\). The complementary minor identity gives
\[
\det (YBY^\top)=(\det G)^2(\det K_2)^n\det T_D(\Sigma).
\]
Thus the equation for \(K_1\) determines an invertible \(K_1\) exactly when both displayed determinant denominators are nonzero. Substituting \(K_1\), dividing the original log likelihood by \(n\) and dropping a constant gives the negative of
\[
F_T(\Sigma)=m\log\det T(\Sigma)-k\log\det\Sigma,\qquad T=T_D.
\]
Local logarithms suffice and give identical algebraic differentials. The restricted score is the full score in \(K_2\) evaluated after solving the \(K_1\) score, by the chain rule, and inversion is invertible. \(F_T\) has scale-independent differential on projective symmetric matrices since the total log degrees cancel. The preceding recovery identifies its critical points on \(\det\Sigma\det T(\Sigma)\ne0\) bijectively with the original critical pairs modulo reciprocal scaling. When \(D\) changes to \(D R\) for \(R\in GL_k\), \(T_D\) changes by target congruence \(T(H)\mapsto R^\top T(H)R\). This leaves all critical points and Hessians unchanged.

## 2. A realizable profile with two nonsingular critical points

Put \(s=m-1\). Consider the map \(T_0\) with diagonal blocks
\[
T_0(H)=\operatorname{diag}(\operatorname{tr}(BH),\operatorname{tr}H,\ldots,\operatorname{tr}H),
\qquad B=\operatorname{diag}(2,1,\ldots,1).
\]
To realize it, use a real symmetric \(mk\times mk\) Gram matrix \(A_0\) in \(k\) blocks of size \(m\). Its diagonal blocks are \(B,I,\ldots,I\), its block \((1,2)\) is \(S=e_1 e_2^\top-e_2 e_1^\top\), and block \((2,1)\) is \(S^\top\). All other blocks away from the diagonal are zero. Because \(H\) is symmetric, \(\operatorname{tr}(SH)=0\). Hence block traces of \(A_0\) give \(T_0\). The only coupled coordinate pairs in \(A_0\) have principal matrices \(\left(\begin{smallmatrix}2&1\\1&1\end{smallmatrix}\right)\) and \(\left(\begin{smallmatrix}1&-1\\-1&1\end{smallmatrix}\right)\). Thus \(A_0\) is positive semidefinite of rank \(mk-1\), with kernel spanned by \(v=(e_2,e_1,0,\ldots,0)\). Factor it as \(W^\top W\) with \(n\) real rows, appending zero rows if needed. Unflatten the \(i\)-th row into the columns of an \(m\times k\) matrix \(D_i\). Block traces reproduce \(T_D=T_0\). In particular \(D^\top D=T_0(I_m)\) is positive definite, so \(D\) is full column rank and equals the kernel of some real rank-\(m_1\) matrix \(Y\) as required.

Use the projective chart in which the lower-right \((m-1)\times(m-1)\) block of \(\Sigma\) has trace \(s\). Along \(\Sigma=\operatorname{diag}(x,I_s)\), the score in \(x\) is
\[
F_T'(x)=m\left(\frac{k-1}{x+s}+\frac{2}{2x+s}\right)-\frac{k}{x}.
\]
Its numerator over \(x(x+s)(2x+s)\) is
\[
m(k-1)x(2x+s)+2mx(x+s)-k(x+s)(2x+s).
\]
The leading coefficient is \(2k(m-1)>0\) and the constant is \(-ks^2<0\). Hence two real roots of opposite sign are distinct and simple. At the three putative poles \(0,-s,-s/2\), the numerator equals \(-ks^2\), \(m(k-1)s^2\), and \(-ms^2/2\), respectively. The roots are valid points of the determinant open set.

Every complementary tangent direction \(H\) in this chart has \(H_{11}=0\) and \(\operatorname{tr}(H_{\mathrm{bottom}})=0\), by taking the \(E_{11}\) direction separately. It satisfies \(T_0(H)=0\) and \(\operatorname{tr}(\Sigma^{-1}H)=0\) along the indicated line. The two roots are therefore critical in the whole chart. For the Hessian, in complementary directions \(H=\left(\begin{smallmatrix}0&u^\top\\u&P\end{smallmatrix}\right)\), its bilinear form with \(H'=\left(\begin{smallmatrix}0&u'^\top\\u'&P'\end{smallmatrix}\right)\) is
\[
k\operatorname{tr}(\Sigma^{-1}H\Sigma^{-1}H')
=k\left(\frac{2u^\top u'}{x}+\operatorname{tr}(PP')\right).
\]
It is nondegenerate because \(x\ne0\) and the trace pairing on traceless symmetric \(s\times s\) matrices is nondegenerate (including the zero-dimensional \(s=1\) case). Its cross term with \(E_{11}\) is zero. The \(x\) Hessian entry is nonzero by root simplicity. This supplies two distinct full nonsingular complex critical points at the constructed profile.

## 3. Generic finiteness in the space of linear profiles

Let \(\mathcal T=\operatorname{Hom}(\operatorname{Sym}_m,\operatorname{Sym}_k)\) over \(\mathbb C\). The critical incidence is cut out on the open subset of \(\mathcal T\times\mathbb P(\operatorname{Sym}_m)\) where both determinants are nonzero by the regular algebraic differential of \(F_T\) in the projective variable. Write \(d=\dim\mathbb P(\operatorname{Sym}_m)\), \(N=\dim\mathcal T\). At any incidence point its derivative in \(T\) alone can be any cotangent vector. Indeed pick a projective chart through \(\Sigma\), so its tangent directions lie in a linear complement \(V\) to \(\mathbb C\Sigma\). For any linear form \(a\) on \(V\) set \(\delta T(\Sigma)=0\) and \(\delta T(H)=a(H)T(\Sigma)/(mk)\) on \(V\). The first variation of the differential at \(H\) equals \(m\operatorname{tr}(T(\Sigma)^{-1}\delta T(H))=a(H)\). Hence the incidence is smooth of dimension \(N\).

A component that dominates \(\mathcal T\) has zero dimensional generic fiber. The finitely many nondominant components can be excluded by deleting the closures of their images. The generic fiber dimension theorem and constructibility therefore give a nonempty Zariski open set of complex \(T\) having finite fibers. The generic cardinality is constant on a possibly smaller open set: each dominant component is generically finite and generically separable in characteristic zero, so it becomes finite étale over some nonempty open, and zero dimensional fibers are contained in the indicated determinant open set by definition of the incidence. Equivalently, one may use quasi-finite constructibility to get constructibility and then generic constancy of the number of geometric points. Section 2 and the complex implicit function theorem give two distinct critical points for every \(T\) in a Euclidean neighborhood of \(T_0\). Every nonempty Zariski open intersects this neighborhood, so the generic cardinality is at least two.

## 4. Dominance and return to samples at the exact budget

Let \(\pi:\operatorname{Sym}_{mk}\to\mathcal T\) send a symmetric block matrix \(A\) to \(H\mapsto[\operatorname{tr}(A_{ab}H)]_{ab}\). This linear map is surjective, since any symmetric arrays of symmetric coefficients can be used as its blocks. Its kernel contains the nonzero \(E\) with cross blocks \(S,S^\top\) as in Section 2 and every other block zero. At the corank-one matrix \(A_0\) the rank-at-most-\(mk-1\) hypersurface is smooth with tangent \(v^\top \delta A v=0\). Here \(v^\top E v=-2\), so adding a suitable multiple of \(E\) to any prescribed preimage variation under \(\pi\) puts it in that tangent hyperplane. The restriction of \(\pi\) to the hypersurface is thus a submersion at \(A_0\). The rank-exactly-\(mk-1\) part with \(\det\pi(A)(I_m)\ne0\) still has dominant image. By symmetry-factorization over \(\mathbb C\), any such \(A\) is a \(W^\top W\) with \(n\ge mk-1\), and its unflattened \(D\) has full column rank because \(D^\top D=\pi(A)(I_m)\). Thus \(D\mapsto T_D\) is dominant on the full-column-rank \(D\) space for each original \(n\), including the least one.

On any chart of full-row-rank samples \(Y\), choose a rational kernel frame \(D(Y)\) by selecting an invertible \(m_1\times m_1\) column minor. The set of full-rank \(D\) whose critical count is finite and at least two is constructible, by the same algebraic critical incidence and constructible fiber-cardinality criterion used for \(\mathcal T\). It contains a nonempty Zariski open by dominance. It is invariant under all changes of kernel frame. There exists at least one \(D\) in this open for which the original chosen chart is available, because the corresponding nonzero Plücker minor is a nonempty open condition in the same full-rank \(D\) space. More explicitly, the inverse image of the good open from \(\mathcal T\) under \(D(Y)R\), for \(R\in GL_k\), is a nonempty open in the product of this \(Y\)-chart with \(GL_k\). Nonemptiness follows from that \(D\) and taking a matrix with kernel \(\mathrm{im}\,D\). Fix an \(R\) at any point of this preimage. Pulling the good open back by the rational map \(Y\mapsto T_{D(Y)R}\) gives a nonempty Zariski open in the \(Y\)-chart. The score identification holds throughout the open. Its complement in complex sample space is a proper algebraic set; taking conjugate intersection of the good opens, or on real samples replacing defining exceptional equations by sums of squares of real and imaginary parts, gives a proper real algebraic exceptional set because real tuples are Zariski dense. This proves the exact generic-data assertion.

The reuse-ready step is the rank-deficit correction: a kernel perturbation \(E\) of the coefficient compression with \(v^\top E v\ne0\) gives a locally dominant projection from the prescribed Gram corank-one stratum. It retains all score equations, not merely their value at a special point. No result here concerns arbitrary sample sizes below \(mk-1\), or claims every complex critical point has positive definite factors.
