# Null controllability at the exceptional odd resonance of a nonlocal heat cascade

[Research question card](../../../problems/open-systems/null-controllability-at-the-exceptional-odd-resonance-of-a-nonlocal-heat-cascade-c4af3ec2-21b.md)

## Original problem

Decide null controllability of the original one-dimensional nonlocal heat cascade (1.13) in the case explicitly left undecided by Remark 5.3, a+8b/(k^2 pi^2)=0 for an odd positive k.

a nonzero, b real, one spatially distributed L² control on a nonempty open subset omega of (0,1) in the first equation, Dirichlet ends, arbitrary initial L² pair, horizon T>0; exceptional constant parameters from failed (1.14).

[Journal of Evolution Equations 25 (2025) 106, Remark 5.3 after Eq. (5.70), specific missing case of Theorem 1.6 (2) with Eq. (1.13) and (1.14)](https://link.springer.com/article/10.1007/s00028-025-01133-2#Sec21)

## Result

Bhandari and Hernández-Santamaría's linear system (1.13) is null-controllable for every $a\ne0$, every real $b$, every nonempty open control region $\omega\subset(0,1)$, every $T>0$, and every initial pair in $L^2(0,1)^2$. There is one distributed control, acting in the first heat equation. This includes every odd resonance $a+8b/(k^2\pi^2)=0$ left undecided in Remark 5.3. [Version of record, Theorem 1.6 and Remark 5.3](https://link.springer.com/article/10.1007/s00028-025-01133-2#FPar38), [preprint](https://arxiv.org/abs/2312.03432).

## Proof and verification

**Scope.** Bhandari and Hernández-Santamaría's linear system (1.13) is null-controllable for every \(a\ne0\), every real \(b\), every nonempty open control region \(\omega\subset(0,1)\), every \(T>0\), and every initial pair in \(L^2(0,1)^2\). There is one distributed control, acting in the first heat equation. This includes every odd resonance \(a+8b/(k^2\pi^2)=0\) left undecided in Remark 5.3. [Version of record, Theorem 1.6 and Remark 5.3](https://link.springer.com/article/10.1007/s00028-025-01133-2#FPar38), [preprint](https://arxiv.org/abs/2312.03432).

## Adjoint modes across the resonance

Write \(L=-\partial_{xx}\) for the Dirichlet Laplacian, \(\lambda_k=(k\pi)^2\), \(e_k=\sqrt2\sin(k\pi x)\), and \(Qf=af+b\int_0^1 f\). On \(H=L^2(0,1)^2\) the positive-sign adjoint operator and observation are
$$
A^*(f,g)=(Lf-Qg,Lg),\qquad B^*(f,g)=f|_\omega.
$$
The semigroup \(e^{-tA^*}\) exists by bounded perturbation of the diagonal Dirichlet heat generator. Set \(q_k=\langle Qe_k,e_k\rangle\), let \(P_k\) be orthogonal projection onto \(e_k\), and define \(w_k\in D(L)\cap e_k^\perp\) by
$$
(L-\lambda_k)w_k=(I-P_k)Qe_k .
\tag{1}
$$
The spectral gap of \(L\) at \(\lambda_k\) gives \(\|w_k\|\le C\|Q\|/k\). In particular the observation shapes are uniformly bounded. Set \(F_k=(e_k,0)\), \(G_k=(w_k,e_k)\); then
$$
(A^*-\lambda_k)F_k=0,\qquad (A^*-\lambda_k)G_k=-q_k F_k.
\tag{2}
$$
These vectors have dense span. A vector orthogonal to every \(F_k\) has first component zero, and then orthogonality to every \(G_k\) forces the second component zero.

Since \(q_k=a+b(\int e_k)^2\), it is \(a\) for even \(k\) and \(a+8b/(k^2\pi^2)\) for odd \(k\). There is at most one zero \(k_0\), and the nonzero \(q_k\)'s have a strictly positive uniform lower bound in modulus, because \(q_k\to a\ne0\). At \(k_0\) the two vectors in (2) are ordinary eigenvectors. Their observations \(e_{k_0}|_\omega,w_{k_0}|_\omega\) are linearly independent. Otherwise \(w_{k_0}\) is a multiple of \(e_{k_0}\) on an open interval in \(\omega\), and (1) would imply \(0=a e_{k_0}(x)+b\int e_{k_0}\) throughout that interval. A nonconstant sine on any open interval and \(a\ne0\) make this impossible. This verifies the spatial rank at the exceptional block without dividing by \(q_{k_0}\).

## A single control meeting all moments

Fix \(T>0\) and an initial pair \(Y_0\). In the time variable \(s=T-t\), take a real temporal biorthogonal family \(h_{k,0},h_{k,1}\in L^2(0,T)\) satisfying
$$
\int_0^T h_{k,i}(s)s^j e^{-\lambda_\ell s}\,ds=\delta_{k\ell}\delta_{ij},
\qquad
\|h_{k,i}\|_{L^2(0,T)}\le C_Te^{Ck}
\quad (i,j=0,1).
\tag{3}
$$
This is the standard multiplicity-two heat biorthogonal estimate used after (5.71) in the source. The norm estimate is also given in Lhachemi–Prieur–Trélat, Appendix B, (73)–(74), with \(N=2\) and the rescaling \(s\mapsto \pi^2s\). This interpolation depends only on \(\{\lambda_k\}\), so (3) holds for all \(a,b\), including the exceptional parameters. [Explicit estimate, Appendix B](https://arxiv.org/pdf/2610.14134v1#page=30).

Let the two required moment data be \(r_k=-\langle Y_0,e^{-TA^*}F_k\rangle\) and \(d_k=-\langle Y_0,e^{-TA^*}G_k\rangle\). From (2) their absolute values are bounded by \(C_{T,a,b}\|Y_0\|e^{-\lambda_k T}\). For \(k\) with \(q_k\ne0\), use \(g_k=e_k|_\omega/\|e_k\|_{L^2(\omega)}^2\). These profiles have uniformly bounded norm since the square of a normalized sine has strictly positive integral on a fixed interval in \(\omega\), converging to the interval length as \(k\to\infty\). Set
$$
U_{k,0}=r_k g_k,\qquad
U_{k,1}=\frac{d_k-\langle U_{k,0},w_k|_\omega\rangle}{q_k}\,g_k .
\tag{4}
$$
At the exceptional \(k_0\), choose \(U_{k_0,0}\) in the span of the two independent observations with inner products \(r_{k_0},d_{k_0}\) against them, respectively, and set \(U_{k_0,1}=0\). This two-dimensional Gram solve is bounded at fixed \(a,b,\omega\).

Now take the single distributed input
$$
u(t,x)=\sum_{k\ge1}\sum_{j=0}^{1} h_{k,j}(T-t)U_{k,j}(x).
\tag{5}
$$
Every profile in (4) and the exceptional Gram solution is \(O(e^{-\lambda_kT}\|Y_0\|)\). The series converges absolutely in \(L^2((0,T)\times\omega)\) by (3). Against \(e^{-sA^*}F_k\) its moment is \(\langle U_{k,0},e_k|_\omega\rangle=r_k\). Against \(e^{-sA^*}G_k\) it is \(\langle U_{k,0},w_k|_\omega\rangle+q_k\langle U_{k,1},e_k|_\omega\rangle=d_k\). Duhamel's formula therefore gives a terminal state orthogonal to every \(F_k,G_k\). Density gives \(Y(T)=0\). Equations (1) and (5) apply to both exceptional and nonexceptional parameters.

The same construction gives a cost locally bounded through every exceptional parameter pair \((a,b)\) with \(a\ne0\). In a small neighborhood, keep the two spatial moments at the formerly exceptional index and continue to put \(U_{k_0,1}=0\). Their Gram determinant stays strictly positive by (1) and continuity. For the other indices \(|q_k|\) stays uniformly bounded below, by a finite-index continuity argument and the uniform large-index bound \(q_k=a+O(k^{-2})\) on bounded parameter sets. The original time and spatial supports are unchanged.

**Prior scope.** Theorem 1.6 (2) settles the nonresonant coefficients, and the authors explicitly leave the odd resonance in Remark 5.3. The mixed geometric/Jordan treatment can use the general block-moment theory of Boyer–Morancey. Equations (1)–(5) pay the missing spatial-rank, convergence and terminal-state steps for the stated exceptional equation. The analytic-kernel theorem of Lissy–Zuazua does not directly apply: the constant spatial kernel has odd Dirichlet sine coefficients proportional to \(1/k\), violating the exponentially weighted output condition (1.11) in their author preprint. In the mode construction the temporal interpolation is inherited, while the replacement of one Jordan interpolation pair by two spatial constraints on the same exponential is specific to the excluded coefficients. [Block moments](https://doi.org/10.5802/crmath.487), [Lissy–Zuazua, weighted kernel hypothesis](https://paginaspersonales.deusto.es/enrique.zuazua/documentos_public/archivos/publicaciones/Lissy-Zuazua.pdf#page=3).
