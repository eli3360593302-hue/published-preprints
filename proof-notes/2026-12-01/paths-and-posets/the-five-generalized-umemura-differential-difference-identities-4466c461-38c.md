# The five generalized Umemura differential–difference identities

[Research question card](../../../problems/paths-and-posets/the-five-generalized-umemura-differential-difference-identities-4466c461-38c.md)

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

## Proof and verification

All five identities (A.12a–e) of [Clarkson–Dunning–Mitchell, arXiv:2602.09756v3](https://arxiv.org/html/2602.09756v3#A1.E12) hold for integers \(m,n\ge 1\) and every complex parameter \(\kappa\), in their original monic \(U\) normalization. The proof uses Darboux identities of the two-block Laguerre Wronskians. The inherited formulas used below are the two discrete identities (A.10a,b) and the differential identities (A.11a,b) from Appendix A.2 of the paper. In particular, neither the logarithmic representations suggested in Remark 4.10 nor (A.13) is used as input.

## 1. Wronskian facts and ground-state insertions

Put \(x=z/2\) and use \(D=\partial_x\) in this proof. Write
\[
P_j^\alpha=L_j^{(\alpha)}(-x),\qquad Q_j^\alpha=e^{-x}L_j^{(\alpha)}(x).
\]
For \(a,b\ge0\), let \(F_{a,b}^\alpha\) be the ordered list of \(Q_j^\alpha\) for the odd \(j=1,\ldots,2a-1\), followed by the \(P_j^\alpha\) for the odd \(j=1,\ldots,2b-1\). Let \(W_{a,b}^\alpha=\operatorname{Wr}(F_{a,b}^\alpha)\), with the empty Wronskian equal to 1. The original normalization becomes
\[
U_{a,b}^{(\alpha)}(2x)=C_{a,b}e^{ax}W_{a,b}^\alpha,\qquad
C_{a,b}=(-1)^a2^{a+b}K_a K_b,\qquad K_a=\prod_{1\le i<a}\frac{(2i+1)!}{i!}.
\tag{1}
\]
This follows by converting all \(z\)-derivative rows to \(x\)-derivatives. The constants are multiplicatively separable in the two indices, and for \(a,b\ge1\) their same-row product ratios are
\[
\frac{C_{a-1,b}C_{a+1,b}}{C_{a,b}^2}=2(2a+1),\qquad
\frac{C_{a,b-1}C_{a,b+1}}{C_{a,b}^2}=2(2b+1).
\tag{2}
\]
As usual \(\operatorname{Wr}(f,g)=fg'-f'g\); the Hirota sign convention in the question is \(D_x(f\bullet g)=f'g-fg'\). Under the change of variables \(zD_z(f\bullet g)=xD_x(f\bullet g)\) on the pulled-back arguments.

The Laguerre equation shows that
\[
L=xD^2+(x+\alpha+1)D,\qquad LP_j^\alpha=jP_j^\alpha,\qquad
LQ_j^\alpha=-(j+\alpha+1)Q_j^\alpha .
\tag{3}
\]
For a seed list \(F\) of \(s\) such eigenfunctions put \(T_F u=\operatorname{Wr}(F,u)/\operatorname{Wr}(F)\). We use the following standard consequences with their proofs for clarity.

1. \(T_F L=\widetilde L_F T_F\), where
   \(\widetilde L_F=xD^2+b_FD+u_F\), \(b_F=x+\alpha+1+s\), and \(u_F\) is a scalar potential. Indeed \(T_F\) is monic of order \(s\). Comparing coefficients of \(D^{s+1}\) gives \(b_F\), and choosing \(u_F\) to cancel the coefficient of \(D^s\) leaves an operator of order at most \(s-1\). It annihilates every seed by (3), and hence is zero by Wronskian invertibility. For \(s=0\), take \(\widetilde L_\varnothing=L\).
2. For arbitrary functions \(f,g\),
   \[
   \operatorname{Wr}(T_F f,T_F g)=\frac{\operatorname{Wr}(F,f,g)}{\operatorname{Wr}(F)}.
   \tag{4}
   \]
   Replace rows \(D^s,D^{s+1}\) of the large Wronskian by \(T_F,DT_F\), respectively, via unit triangular row operations. Expansion in the last two rows gives (4).
3. If \(S=F\setminus\{a\}\), \(\psi=T_S a\), \(v=\psi'/\psi\) and \(La=\lambda_a a\), then \(T_F=(D-v)T_S\), since both sides are monic of the same order with the same independent kernel. The scalar factorization
   \[
   \widetilde L_S-\lambda_a=(xD+b_S+xv)(D-v)
   \tag{5}
   \]
   follows by expanding the product and using \(\widetilde L_S\psi=\lambda_a\psi\). Thus \((xD+b_S+xv)T_F f=(\lambda_f-\lambda_a)T_S f\) when \(Lf=\lambda_f f\).

The elementary Laguerre contiguous identities give
\[
DP_j^\alpha=P_{j-1}^{\alpha+1},\quad DQ_j^\alpha=-Q_j^{\alpha+1},\quad
(D+1)P_j^\alpha=P_j^{\alpha+1},\quad
(D+1)Q_j^\alpha=-Q_{j-1}^{\alpha+1}.
\tag{6}
\]
Here a negative index means zero. For example, \(L_j^{(\alpha+1)}=L_j^{(\alpha)}+L_{j-1}^{(\alpha+1)}\) and \((L_j^{(\alpha)})'=-L_{j-1}^{(\alpha+1)}\) give all four. Inserting \(P_0=1,P_1=x+\alpha+1\) at the front of a Wronskian applies \(D^2\) to the remaining functions by expansion on the two new columns. Inserting \(Q_0,Q_1\) instead applies \((D+1)^2\) and contributes the factor \(-e^{-2x}\): remove the common gauge \(e^{-x}\) from every column and use the two affine functions \(1,-x+\alpha+1\). The gauge identity \(\operatorname{Wr}(gf_1,\ldots,gf_l)=g^l\operatorname{Wr}(f_1,\ldots,f_l)\) follows by triangular row operations. In particular, for \(F=F_{m,n}^\alpha\) and \(s=m+n\),
\[
\begin{aligned}
\operatorname{Wr}(F,P_0,P_{2n+1})&=(-1)^n W_{m,n}^{\alpha+2},&
\operatorname{Wr}(F,Q_0,Q_{2m+1})&=(-1)^{m+1}e^{-2x}W_{m,n}^{\alpha+2},\\
\operatorname{Wr}(F,P_0)&=(-1)^n W_{m,n-1}^{\alpha+2},&
\operatorname{Wr}(F,P_{2n+1})&= W_{m,n+1}^\alpha,\\
\operatorname{Wr}(F,Q_0)&=(-1)^{s+1}e^{-2x}W_{m-1,n}^{\alpha+2},&
\operatorname{Wr}(F,Q_{2m+1})&=(-1)^n W_{m+1,n}^\alpha .
\end{aligned}
\tag{7}
\]
For the \(P_0\) formulas, move \(P_0\) to the front past \(s\) entries and \(P_1\) to second place past \(m\) entries. For the two-insertion \(Q_0\) formula, move \(Q_0\) to the front past \(s\) entries and move \(Q_{2m+1}\) left of the \(n\) P-seeds. \(Q_1\) is then already second. Without \(Q_{2m+1}\) the latter permutation is omitted. Apply the two-column operations just described and (6).

These arguments work on the domain of invertible Wronskians, equivalently in the rational-function field of \(x,\alpha\) with the exponential gauges. Each unnormalized Wronskian of an initial two-block list is nonzero, by the monic formula (1). All conclusions after gauging are polynomial identities. Hence they also hold at Wronskian zeros and all exceptional values of the parameters.

## 2. (A.12a) and (A.12b)

Take \(\alpha=2\kappa\), \(F=F_{m,n}^\alpha\), \(a=Q_{2m-1}^\alpha\), and \(S=F_{m-1,n}^\alpha\). In this section reuse \(W_S=\operatorname{Wr}(S)\), \(W_F=\operatorname{Wr}(F)\), and \(p=T_F P_0\). The function \(v\) in (5) is \((\log(W_F/W_S))'\), since the insertion of \(a\) changes that Wronskian only by the fixed reordering sign. Its eigenvalue is \(-\alpha-2m\), while \(LP_0=0\). Applying (5) to \(P_0\) gives
\[
xD_x(W_S\bullet W_Fp)=b_S W_S W_Fp -(\alpha+2m)W_F\operatorname{Wr}(S,P_0),\qquad
b_S=x+\alpha+m+n.
\tag{8}
\]
For the sign, the left member is \(-W_SW_F(xp'+xvp)\).

Now \(W_Fp=(-1)^n W_{m,n-1}^{\alpha+2}\) and \(\operatorname{Wr}(S,P_0)=(-1)^n W_{m-1,n-1}^{\alpha+2}\). Passing to the \(U\)'s in (1) adds \(-x\) to the first coefficient in (8) because the gauges of the two Hirota arguments are \(e^{(m-1)x}\) and \(e^{mx}\). The four normalization constants cancel by separability. We obtain
\[
zD_z(U_{m-1,n}^{(\alpha)}\bullet U_{m,n-1}^{(\alpha+2)})
=(\alpha+m+n)U_{m-1,n}^{(\alpha)}U_{m,n-1}^{(\alpha+2)}
-(\alpha+2m)U_{m,n}^{(\alpha)}U_{m-1,n-1}^{(\alpha+2)}.
\tag{9}
\]
In the inherited (A.10b) set its parameter to \(\alpha+1\):
\[
2U_{m,n}^{(\alpha)}U_{m-1,n-1}^{(\alpha+2)}
=U_{m,n-1}^{(\alpha+2)}U_{m-1,n}^{(\alpha)}
+U_{m,n-1}^{(\alpha)}U_{m-1,n}^{(\alpha+2)}.
\tag{10}
\]
Substituting (10) in (9), with \(\alpha=2\kappa\), gives (A.12a).

For the second formula, directly reorder the reversed Wronskians in the original definition. At \(-z\) each seed is \(e^{z/2}\) times the opposite kind of seed at \(z\). The Wronskian row sign, block permutation and normalization ratio give
\[
U_{m,n}^{(\alpha)}(-z)=(-1)^{m(m+1)/2+n(n+1)/2}U_{n,m}^{(\alpha)}(z).
\tag{11}
\]
The three contributing signs are \((-1)^{(m+n)(m+n-1)/2}\), \((-1)^{mn}\) and \((-1)^{m+n}\). Apply (A.12a) at \((n,m,-z)\), then use (11); the signs of every product agree, and \(zD_z\) is invariant under reflecting the variable. The result is (A.12b).

## 3. (A.12c)

Take \(\alpha=2\kappa+1\), \(S=F_{m-1,n-1}^\alpha\), \(a=Q_{2m-1}^\alpha\), \(b=P_{2n-1}^\alpha\). Use \(p=T_Sa,\ q=T_Sb\). The transformed eigenvalues are \(-\alpha-2m\) and \(2n-1\). Their difference is \(2(m+n+\kappa)\). For \(J=\operatorname{Wr}(p,q)\), subtract the two eigenvalue equations in (3) after intertwining to obtain
\[
xJ'+b_S J=2(m+n+\kappa)pq,\qquad b_S=x+\alpha+m+n-1.
\tag{12}
\]
By (4), \(W_{m,n}^\alpha/W_S=(-1)^{n-1}J\). Also \(W_S^2 p q=(-1)^{n-1}W_{m,n-1}^\alpha W_{m-1,n}^\alpha\), since the last \(Q\)-seed crosses \(n-1\) P-seeds in both reorders. As \(D_x(W_S\bullet W_S J)=-W_S^2J'\), equation (12) converts by (1) and the same gauge correction \(-x\) to
\[
z D_z(U_{m-1,n-1}^{(\alpha)}\bullet U_{m,n}^{(\alpha)})
=(\alpha+m+n-1) U_{m-1,n-1}^{(\alpha)}U_{m,n}^{(\alpha)}
-2(m+n+\kappa)U_{m,n-1}^{(\alpha)}U_{m-1,n}^{(\alpha)}.
\tag{13}
\]
By inherited (A.10a), twice the second product on the right is \(U_{m-1,n-1}^{(\alpha)}U_{m,n}^{(\alpha)}+U_{m-1,n-1}^{(\alpha+2)}U_{m,n}^{(\alpha-2)}\). Substitution into (13) gives (A.12c), since \(\alpha-1-\kappa=\kappa\).

## 4. (A.13), then (A.12d) and (A.12e)

Set \(\alpha=\kappa-1\), \(F=F_{m,n}^\alpha\), and
\[
f=T_F P_0,\quad g=T_F P_{2n+1},\quad h=T_F Q_0,\quad j=T_F Q_{2m+1},\qquad
\epsilon=(-1)^{m+n+1}.
\]
By (4) and the two double-insertion formulas (7), \(J_P=\operatorname{Wr}(f,g)\) and \(J_Q=\operatorname{Wr}(h,j)\) satisfy \(J_P=\epsilon e^{2x}J_Q\). By (3) and intertwining, their equations, with the same first-order coefficient \(b_F\), are
\[
xJ_P'+b_FJ_P=(2n+1)fg,\qquad xJ_Q'+b_FJ_Q=-(2m+1)hj.
\]
Differentiate the exponential relation and subtract the equations to get
\[
2xJ_P=(2n+1)fg+\epsilon e^{2x}(2m+1)hj .
\tag{14}
\]
Use (7) for both single insertions in each product and (4) for \(J_P\). The three terms in (14) carry the same sign \((-1)^n\) after multiplying by \(W_{m,n}^{\alpha\,2}\). It follows that
\[
2xW_{m,n}^{\alpha}W_{m,n}^{\alpha+2}
=(2m+1)W_{m-1,n}^{\alpha+2}W_{m+1,n}^{\alpha}
 +(2n+1)W_{m,n-1}^{\alpha+2}W_{m,n+1}^{\alpha}.
\]
All products have the common gauge \(e^{2mx}\). By (2), converting to \(U\) and multiplying by 2 gives exactly
\[
2zU_{m,n}^{(\kappa-1)}U_{m,n}^{(\kappa+1)}
=U_{m-1,n}^{(\kappa+1)}U_{m+1,n}^{(\kappa-1)}
+U_{m,n-1}^{(\kappa+1)}U_{m,n+1}^{(\kappa-1)}.
\tag{15}
\]
Thus (A.13) itself has been derived. Finally, (A.11a) gives \(D_z(U_{m+1,n}^{(\kappa-1)}\bullet U_{m-1,n}^{(\kappa+1)})=(2m+1)U_{m,n}^{(\kappa-1)}U_{m,n}^{(\kappa+1)}\), and (A.11b) does the corresponding n-step. Multiply each by \(2z\) and apply (15) to get (A.12d) and (A.12e).

## Source interface

[Masuda–Ohta–Kajiwara, Nagoya Math. J. 168 (2002), Prop. 4.1](https://doi.org/10.1017/S0027763000008321) uses related bilinear Plücker formulas in its Laguerre determinantal convention. [Masuda, Studies in Applied Mathematics 155 (2025), Appendix A](https://doi.org/10.1111/sapm.70109) is the source cited for (A.11). The exact normalized statements used here can be read in [the original paper, Appendix A.2 at (A.8)–(A.11)](https://arxiv.org/html/2602.09756v3#A1.SS2). The paper separately marks the later logarithmic formulas as checked by CAS for small indices. The [November same-author successor, §3.2](https://arxiv.org/html/2611.18335#S3.SS2) recovers product formulas and relates Schlesinger translations; it does not supply the logarithmic formulas or the A.12 proof. The present proof does not rely on equality of Painlevé parameters identifying rational expressions.
