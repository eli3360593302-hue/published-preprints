# The five generalized Umemura differential–difference identities

[Read the full proof](../../proof-notes/2026-12-01/paths-and-posets/the-five-generalized-umemura-differential-difference-identities-4466c461-38c.md)

**Independently checked answer**

## Original problem

Setting (all notation fixed here). For an integer j >= 0 and a parameter a let L_j^{(a)}(x) be the Laguerre polynomial L_j^{(a)}(x) = (x^{-a} e^{x}/j!) (d^j/dx^j)(x^{j+a} e^{-x}). For a parameter kappa put phi_j^{(kappa)}(z) = e^{-z/2} L_j^{(kappa)}(z/2) and psi_j^{(kappa)}(z) = L_j^{(kappa)}(-z/2). For integers m, n >= 0 define the generalised Umemura polynomial U_{m,n}^{(kappa)}(z) = c_{m,n} e^{mz/2} Wr( phi_1^{(kappa)}, phi_3^{(kappa)}, ..., phi_{2m-1}^{(kappa)}, psi_1^{(kappa)}, psi_3^{(kappa)}, ..., psi_{2n-1}^{(kappa)} ), where Wr(f_1,...,f_N) = det[ d^{i-1} f_j / dz^{i-1} ]_{i,j=1}^{N} is the ordinary Wronskian in z of the listed m+n functions taken in that order, U_{0,0}^{(kappa)}(z) = 1, and c_{m,n} = (-1)^m 2^{(m+n)(m+n+1)/2} prod_{j=1}^{m-1} (2j+1)!/j! prod_{k=1}^{n-1} (2k+1)!/k! (empty products equal 1). With this normalisation U_{m,n}^{(kappa)}(z) is a monic polynomial in z of degree m(m+1)/2 + n(n+1)/2 obeying the symmetry U_{m,n}^{(kappa)}(z) = U_{n,m}^{(-kappa-2m-2n)}(z); it agrees, up to an explicit nonzero constant factor, with the determinant of Laguerre polynomials R_{m,n}^{(l)}(z) of Masuda, Ohta and Kajiwara. Let D_z denote the Hirota bilinear derivative D_z(f . g) = (df/dz) g - f (dg/dz).

Problem. Prove that for every pair of integers m >= 1, n >= 1 and every value of the parameter kappa the following five bilinear differential-difference identities hold:
(i)  z D_z( U_{m-1,n}^{(2kappa)} . U_{m,n-1}^{(2kappa+2)} ) = (n+kappa) U_{m-1,n}^{(2kappa)} U_{m,n-1}^{(2kappa+2)} - (m+kappa) U_{m,n-1}^{(2kappa)} U_{m-1,n}^{(2kappa+2)};
(ii) z D_z( U_{m,n-1}^{(2kappa)} . U_{m-1,n}^{(2kappa+2)} ) = (m+kappa) U_{m,n-1}^{(2kappa)} U_{m-1,n}^{(2kappa+2)} - (n+kappa) U_{m-1,n}^{(2kappa)} U_{m,n-1}^{(2kappa+2)};
(iii) z D_z( U_{m-1,n-1}^{(2kappa+1)} . U_{m,n}^{(2kappa+1)} ) = kappa U_{m-1,n-1}^{(2kappa+1)} U_{m,n}^{(2kappa+1)} - (m+n+kappa) U_{m-1,n-1}^{(2kappa+3)} U_{m,n}^{(2kappa-1)};
(iv) 2z D_z( U_{m+1,n}^{(kappa-1)} . U_{m-1,n}^{(kappa+1)} ) = (2m+1) { U_{m-1,n}^{(kappa+1)} U_{m+1,n}^{(kappa-1)} + U_{m,n-1}^{(kappa+1)} U_{m,n+1}^{(kappa-1)} };
(v)  2z D_z( U_{m,n+1}^{(kappa-1)} . U_{m,n-1}^{(kappa+1)} ) = (2n+1) { U_{m-1,n}^{(kappa+1)} U_{m+1,n}^{(kappa-1)} + U_{m,n-1}^{(kappa+1)} U_{m,n+1}^{(kappa-1)} }.

These five relations are precisely what is obtained by equating the product (ratio-of-four-polynomials) expressions for a known family of rational solutions of the fifth Painleve equation with alternative logarithmic-derivative expressions for the same solutions, and at present they are supported only by computer-algebra verification for several small values of m and n. Is a proof available from the determinantal (Wronskian) representation of U_{m,n}^{(kappa)} by means of the Desnanot-Jacobi, or 'Lewis Carroll', identity D . D[i,k ; j,l] = D[i ; j] D[k ; l] - D[k ; j] D[i ; l], valid for any determinant D, where D[i ; j] is the minor obtained by deleting row i and column j of D and D[i,k ; j,l] is obtained by deleting rows i, k and columns j, l? Give such a proof (or any complete proof) valid for all m >= 1, n >= 1 and all kappa.

As in arXiv:2602.09756 Remark 4.10 / Appendix A.

[Remark 4.10, Section 4.2 (arXiv:2602.09756)](https://arxiv.org/abs/2602.09756)

## Result

Now $W_Fp=(-1)^n W_{m,n-1}^{\alpha+2}$ and $\operatorname{Wr}(S,P_0)=(-1)^n W_{m-1,n-1}^{\alpha+2}$. Passing to the $U$'s in (1) adds $-x$ to the first coefficient in (8) because the gauges of the two Hirota arguments are $e^{(m-1)x}$ and $e^{mx}$. The four normalization constants cancel by separability. We obtain

$$
zD_z(U_{m-1,n}^{(\alpha)}\bullet U_{m,n-1}^{(\alpha+2)})
=(\alpha+m+n)U_{m-1,n}^{(\alpha)}U_{m,n-1}^{(\alpha+2)}
-(\alpha+2m)U_{m,n}^{(\alpha)}U_{m-1,n-1}^{(\alpha+2)}.
\tag{9}
$$

In the inherited (A.10b) set its parameter to $\alpha+1$:

$$
2U_{m,n}^{(\alpha)}U_{m-1,n-1}^{(\alpha+2)}
=U_{m,n-1}^{(\alpha+2)}U_{m-1,n}^{(\alpha)}
+U_{m,n-1}^{(\alpha)}U_{m-1,n}^{(\alpha+2)}.
\tag{10}
$$

Substituting (10) in (9), with $\alpha=2\kappa$, gives (A.12a).

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
