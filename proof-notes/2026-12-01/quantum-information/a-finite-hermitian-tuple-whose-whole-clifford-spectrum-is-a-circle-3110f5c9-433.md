# a finite Hermitian tuple whose whole Clifford spectrum is a circle

[Research question card](../../../problems/quantum-information/a-finite-hermitian-tuple-whose-whole-clifford-spectrum-is-a-circle-3110f5c9-433.md)

## Original problem

For all finite d,n and Hermitian matrices A_1,…,A_d in M_n(C), the Clifford spectrum of the tuple is never a one-manifold.

Use the full zero set of the Hermitian Clifford localizer with its ordinary subspace topology (faithful Clifford representation); finite dimension, any d. A compact connected smooth embedded circle satisfies any without-boundary interpretation.

[VOR §8, Conjecture 8.3, PDF p.18](https://arxiv.org/abs/2305.12026)

## Result

Original: Alexander Cerjan and Terry A. Loring, *Even spheres as joint spectra of matrix models*, J. Math. Anal. Appl. 531 (2024), 127892, [author-hosted VOR §8 Conjecture 8.3, PDF p.18](https://alexcerjan.com/documents/papers/loring_even_spheres_jmaa_2024.pdf#page=18), [arXiv:2305.12026](https://arxiv.org/abs/2305.12026). The conjecture excludes one-manifold Clifford spectra for all finite Hermitian tuples. The five $10\times10$ matrices below give the entire zero set as an embedded circle, providing a strict counterexample.

## Proof and verification

Original: Alexander Cerjan and Terry A. Loring, *Even spheres as joint spectra of matrix models*, J. Math. Anal. Appl. 531 (2024), 127892, [author-hosted VOR §8 Conjecture 8.3, PDF p.18](https://alexcerjan.com/documents/papers/loring_even_spheres_jmaa_2024.pdf#page=18), [arXiv:2305.12026](https://arxiv.org/abs/2305.12026). The conjecture excludes one-manifold Clifford spectra for all finite Hermitian tuples. The five \(10\times10\) matrices below give the entire zero set as an embedded circle, providing a strict counterexample.

## Tuple and claim

Let \(X,Y,Z\) be the Pauli matrices, \(g_1=X,g_2=Y,g_3=Z\), and let \(B_1=2X,B_2=2Y,B_3=Z\). Write \(\mu=\sqrt3/2\) and \(a=(\mu,0,0)\). On \((\mathbb C^2)^5\), use
\[
A_j=\operatorname{diag}(a_j I_2,0,B_j,0,a_j I_2)
\quad(1\le j\le3).
\]
Let \(C\) have the \(2\times2\) block \(\mu I_2\) at the four positions \((i,i+1)\), other blocks zero. Put \(A_4=(C+C^*)/2\) and \(A_5=(C^*-C)/(2i)\). All are Hermitian. Then
\[
\Lambda(A_1,\ldots,A_5)
=\{(x_1,x_2,0,0,0):x_1^2+x_2^2=3/4\}.
\tag{1}
\]

## Exact outermost circle for the seed

The three-coordinate seed \(K(x)=\sum_{j=1}^3(B_j-x_j I_2)\otimes g_j\) has determinant
\[
\det K(x)=(|x|^2-3)(|x|^2+5)+12x_3^2 .
\tag{2}
\]
For completeness, this is a determinant of the following \(4\times4\) matrix, with \(u=x_1-i x_2\) and \(h=x_3\), so it can be checked by expansion:
\[
\begin{pmatrix}
1-h&-u&0&0\\
-\bar u&-1+h&4&0\\
0&4&-1-h&-u\\
0&0&-\bar u&1+h
\end{pmatrix}.
\]
Indeed the two corner-pair product factors are \(-[(1-h)^2+|u|^2]\) and \(-[(1+h)^2+|u|^2]\), and the middle edge subtracts \(16(1-h^2)\). Expanding yields (2). It follows that all zeros have radius at most \(\sqrt3\) and that the zeros at radius \(\sqrt3\) are exactly \(\{x_3=0,\ |x|=\sqrt3\}\).

## Returning the circle as the entire spectrum

This uses the reflected scalar-link chain from #10722 v4003, Sections 3–4, with a different seed, a smaller spinor, and the new outermost-circle equality test (2). Here is a self-contained application.

Take \(\Gamma_j=Z\otimes g_j\) for \(j\le3\), \(\Gamma_4=X\otimes I_2\), \(\Gamma_5=Y\otimes I_2\). This is one irreducible complex Clifford representation. Negating all five generators gives the other one, changing the sign of the whole localizer but not its singularities. The computed zero set is therefore the zero set in the faithful representation as well.

Write \(w=x_4+i x_5\), \(x=(x_1,x_2,x_3)\), and \(G(x)=\sum_j x_jg_j\). With the two spinor chiralities denoted \(p_j,m_j\) at each of the five physical blocks, the localizer is a path in the block order
\[
m_1,p_1,m_2,p_2,m_3,p_3,m_4,p_4,m_5,p_5.
\]
The diagonal blocks at \(p_j,m_j\) are \(D_j,-D_j\), with \(D_j=H_j-I_2\otimes G(x)\), where \(H_1=H_5=I_2\otimes G(a)\), \(H_2=H_4=0\), and \(H_3=\sum_j B_j\otimes g_j\). The within-site edges have scalar modulus \(|w|\) and the intersite edges are scalar \(\mu\). This follows from the off-diagonal chirality block \((C-\overline w I)\otimes I_2\). Scalar phases make all the links real and nonnegative.

If \(w\ne0\), split at the central edge and enumerate the two halves from that edge outwards. Reflection negates the diagonal blocks, as \(H_j=H_{6-j}\). Alternating signs \(+,-,+,-,+\) on the second half negate its internal links and leave the central link positive. The resulting localizer is
\[
\begin{pmatrix}P&|w|E\\|w|E&-P\end{pmatrix},
\qquad E=\operatorname{diag}(I_4,0,0,0,0),
\]
where \(P\) is the self-adjoint five-site half-path with every neighbouring link nonzero and scalar times \(I_4\). Rotating the two half indices in the Pauli representation gives the off-diagonal operator with blocks \(P+i|w|E\) and its adjoint. A vector \(v\) in either kernel must have first block zero, by the imaginary part of its quadratic form. Then \(Pv=0\), and the nonzero scalar links propagate the zero first block along the whole half-path. Hence the localizer is invertible for every transverse \(w\ne0\).

At \(w=0\) the only components are the two isolated end sites and four intersite dimers. The end blocks vanish only at \(x=a\), by \(G(v)^2=|v|^2 I_2\). The isolated end sites thus contribute a point already on the circle in (1). Each dimer, up to exchanging its halves, an overall sign and a link sign, is
\[
\begin{pmatrix}H'-I_2\otimes G(x)&\mu I_4\\
\mu I_4&I_2\otimes G(x)\end{pmatrix},
\quad
H'\in\left\{I_2\otimes G(a),\ \sum_j B_j\otimes g_j\right\}.
\]
The invertible link implies invertibility at \(x=0\). At \(r=|x|>0\), the lower diagonal block is invertible and its Schur complement is \(H'-I_2\otimes G((1+\mu^2/r^2)x)\). The rescaled radius is \(r+\mu^2/r\ge2\mu=\sqrt3\). The \(H'=I_2\otimes G(a)\) dimers never have a kernel because \(|a|=\mu\). For the two seed dimers, (2) forces equality, so \(r=\mu\) and \(x_3=0\). At every such point (2) ensures actual singularity. This proves both inclusions in (1).

## Prior and reuse scope

The 2025 Cerjan–Lauric–Loring [JMAA 129241 §3](https://www.alexcerjan.com/documents/papers/lauric_multivar_pseudo_jmaa_2025.pdf#page=4) explicitly distinguishes the conjecture in finite dimensions from its infinite-dimensional circles, including (3.1) for the bilateral shift. Neither it nor the noncommuting infinite-dimensional cases supply finite matrices. [Sykora arXiv:2611.23087v1](https://arxiv.org/pdf/2611.23087), §3, and [Cerjan–Lauric–Loring arXiv:2602.15302v1](https://arxiv.org/html/2602.15302v1), Proposition 2.1, give finite \(2\times2\) seed determinants; the classification has no full circle among such tuples. Formula (2) is a special case of their general finite-seed determinant and is verified above. The new part is the exact return to a finite tuple with the entire one-dimensional spectrum, including the transverse invertibility and exclusion of unwanted interior points. The sign reflection and Schur complement are reused from #10722, which instead answers a separate existence question about non-orientability and has a two-dimensional spectrum. Title, source version, author successors and finite-circle aliases were checked in arXiv, journal/author pages, GitHub and Lean on 2026-12-01. No same-contract finite whole spectrum was found.
