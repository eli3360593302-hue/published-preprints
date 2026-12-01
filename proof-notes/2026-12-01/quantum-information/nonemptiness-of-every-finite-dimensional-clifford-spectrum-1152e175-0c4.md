# nonemptiness of every finite-dimensional Clifford spectrum

[Research question card](../../../problems/quantum-information/nonemptiness-of-every-finite-dimensional-clifford-spectrum-1152e175-0c4.md)

## Original problem

For every finite d,n≥1 and every Hermitian A_1,…,A_d in M_n(C), there exists λ∈R^d such that the Clifford localizer Σ_j(A_j−λ_jI)⊗Γ_j is singular.

The source's faithful complex Clifford family. No commutation or smallness condition.

[VOR §8 Conjecture 8.1, PDF p.18; same conjecture in arXiv:2602.15302v1 §1.](https://arxiv.org/abs/2305.12026)

## Result

**Claim.** For every $d,n\ge1$, every Hermitian $A_1,\ldots,A_d\in M_n(\mathbb C)$, and a faithful complex Clifford representation, there is a real $\lambda$ for which

$$
L(\lambda)=\sum_{j=1}^d (A_j-\lambda_j I_n)\otimes\Gamma_j
$$

is singular. For a finite spinor representation, a singularity already lies in each open ball about the origin with radius $R>\|L(0)\|$. The result uses the exact matrix localizer and does not assume pairwise commutation.

## Proof and verification

Original: Cerjan and Loring, *Even spheres as joint spectra of matrix models*, J. Math. Anal. Appl. 531 (2024), 127892, [author-hosted VOR §8 Conjecture 8.1, PDF p.18](https://alexcerjan.com/documents/papers/loring_even_spheres_jmaa_2024.pdf#page=18), attributed in that paragraph to Kisil. It asks whether every finite tuple of Hermitian matrices has nonempty Clifford spectrum. The 2026 Cerjan–Lauric–Loring [arXiv:2602.15302v1, §1](https://arxiv.org/html/2602.15302v1#S1) restates the general problem and proves the case of three \(2\times2\) matrices.

**Claim.** For every \(d,n\ge1\), every Hermitian \(A_1,\ldots,A_d\in M_n(\mathbb C)\), and a faithful complex Clifford representation, there is a real \(\lambda\) for which
\[
L(\lambda)=\sum_{j=1}^d (A_j-\lambda_j I_n)\otimes\Gamma_j
\]
is singular. For a finite spinor representation, a singularity already lies in each open ball about the origin with radius \(R>\|L(0)\|\). The result uses the exact matrix localizer and does not assume pairwise commutation.

## Even \(d=2m\)

Use an irreducible representation of the complex Clifford generators \(\Gamma_j\) on \(S\). The chirality \(J=i^m\Gamma_1\cdots\Gamma_{2m}\) is a self-adjoint involution and anticommutes with every \(\Gamma_j\). Write \(S=S^+\oplus S^-\) for the \(\pm1\) eigenspaces. They have the same positive dimension \(s\), since \(\Gamma_{2m}\) interchanges them isometrically. Set \(V_\pm=\mathbb C^n\otimes S^\pm\).

The two chiral blocks of \(L(\lambda)\) are off-diagonal and are adjoints. Identify \(V_-\) with \(V_+\) by the restriction of \(I_n\otimes\Gamma_{2m}\). On \(V_+\) the \(+\) to \(-\) block becomes \(F(\lambda)=F(0)-C_n(\lambda)\), where \(C_n=I_n\otimes C\) and
\[
C(\lambda)=\lambda_{2m} I_{S^+}+\sum_{j=1}^{2m-1}\lambda_j T_j,
\qquad T_j=(\Gamma_{2m}\Gamma_j)|_{S^+}.
\]
The \(T_j\) are skew-adjoint, square to \(-I\), and anticommute pairwise. The full localizer is singular exactly when \(F\) is. The Clifford norm identity gives \(C_n(\lambda)^* C_n(\lambda)=|\lambda|^2 I_{V_+}\).

On the boundary of the ball of radius \(R>\|L(0)\|\), the homotopy \(tF(0)-C_n(\lambda)\), \(0\le t\le1\), stays invertible by the norm identity and \(\|F(0)\|\le\|L(0)\|\). Consequently the boundary family is homotopic through invertibles to \(u\mapsto -R C_n(u)\) on the unit sphere. If the localizer were nonsingular throughout the ball, that boundary family would extend through the ball within the invertible group. We now rule this out with a direct integral.

On \(GL(ns,\mathbb C)\), put \(\Theta=G^{-1}dG\) and \(q=2m-1\). The complex differential form \(\operatorname{tr}(\Theta^q)\) is closed. Indeed \(d\Theta=-\Theta^2\), so by the signed product rule \(d\operatorname{tr}(\Theta^q)=-\operatorname{tr}(\Theta^{q+1})\). Graded cyclicity gives \(\operatorname{tr}(\Theta^{q+1})=-\operatorname{tr}(\Theta^{q+1})=0\). All products here combine matrix multiplication with the exterior product. By Stokes, the integral of this closed form is unchanged by smooth homotopies on the sphere, and is zero for a smooth map extending to its ball. The maps in this proof are explicit linear or affine smooth maps into the invertibles wherever that condition is invoked. A nonzero constant factor \(-R\) does not alter \(\Theta\).

The trace form pulled back by \(C_n\) to \(S^{2m-1}\) is invariant under \(SO(2m)\): each rotation is implemented on the Clifford generators by unitary products of two-plane lifts \(\exp(t\Gamma_i\Gamma_j/2)\). These lifts commute with chirality. On the chiral block a rotation is thus implemented by constant left and right unitaries, and the Maurer–Cartan form changes by constant conjugation on its domain. Hence the pulled-back trace form is a constant multiple of the usual oriented volume form. To evaluate the constant up to orientation sign, at \(u=e_{2m}\) one has \(C(u)=I\) and \(dC(e_j)=T_j\) for \(1\le j<2m\). The value on this tangent frame is
\[
n(2m-1)!\operatorname{tr}_{S^+}(T_1\cdots T_{2m-1}).
\]
The factor \((2m-1)!\) follows because each permutation gives the same signed Clifford product. In fact
\[
(\Gamma_{2m}\Gamma_1)\cdots(\Gamma_{2m}\Gamma_{2m-1})
=(-1)^m\Gamma_1\cdots\Gamma_{2m}
=(-1)^m i^{-m} J.
\]
This follows by moving all appearances of \(\Gamma_{2m}\) to the left and then moving the one remaining appearance to the right. Its restriction to \(S^+\) is a nonzero scalar times the identity. The displayed tangent-frame value is nonzero, and the sphere volume is strictly positive, so the integral is nonzero. This contradicts extension through the ball and proves the even-dimensional claim. This is the winding detection of the complex Clifford symbol; the direct trace calculation avoids depending on a convention for the sign or normalization of the Bott generator.

## Odd \(d\) and representation independence

For odd \(d\) append the zero matrix as \(A_{d+1}\). Use an irreducible complex Clifford representation in the even ambient dimension \(d+1\). At \((\lambda,t)\) the square of the padded localizer is the square of the old part (using the restriction of that representation) plus \(t^2 I\), by anticommutation with the additional generator. As the old part is Hermitian, a singularity in the padded problem has \(t=0\). The restriction is faithful: the odd Clifford algebra has two simple components distinguished by the volume sign, and conjugation by the extra generator exchanges them. Equivalently, both components must occur. Thus the zero set at \(t=0\) is the original one.

For even \(d\) the complex Clifford algebra is simple, so the localizer in a faithful representation is a sum of copies of the irreducible case. For odd \(d\), the same argument applies componentwise; the two irreducible spectra agree since negating all \(d\) generators swaps the volume sign and negates the full localizer. These observations also identify the spectra for faithful representations with repeated multiplicities. The norm of the original localizer at zero is the same in these finite faithful representations and in the padded calculation, so the stated radius claim follows as well.

## Prior boundary

The standard Clifford symbol as the Bott class is due to [Atiyah–Bott–Shapiro, *Clifford Modules*, §11, in particular Theorem (11.5)](https://www.math.ens.psl.eu/~benoist/refs/ABS.pdf). The closed odd form is the corresponding classical winding test. The new application is to use the exact finite localizer's chiral block as the putative extension of this symbol and to return odd dimensions with the original square identity. The spectrum here is not the Cauchy/monogenic spectral set. [Kisil–Ramírez de Arellano, arXiv:funct-an/9502006v1](https://arxiv.org/pdf/funct-an/9502006), Definition 3.13 and Lemma 3.14, define and establish nonemptiness for the singular set of a monogenic Cauchy-series construction. DeBonis–Loring–Sverdlov [arXiv:1911.00751v2 §1](https://arxiv.org/pdf/1911.00751#page=2) attributes Clifford nonemptiness to Kisil without giving a fresh proof. The later Cerjan–Loring VOR §8 and Cerjan–Lauric–Loring 2026 §1 expressly identify the gap in this attribution: equality of these two spectra does not hold in general. [Kisil 1996](https://doi.org/10.1090/S1079-6762-96-00004-2) is publisher-listed, but its original full PDF could not be retrieved by the checked public route. The recent [Sykora arXiv:2611.23087v1](https://arxiv.org/pdf/2611.23087), §3 and final paragraph in §4, proves the general \(n=2\) case and still states the conjecture for general \(n\). The title, authors, aliases of the localizer and nonemptiness claim, and the topological proof route were searched across journal/author pages, arXiv, primary Clifford-symbol literature and GitHub/Lean on 2026-12-01. No prior proof of the exact general finite matrix statement was located in those checked sources.
