# Both second factors give the same $C_p$-Tambara $K$-theory away from $p$

[Research question card](../../../problems/open-systems/both-second-factors-give-the-same-c-p-tambara-k-theory-away-from-p-37b5f9d9-e8a.md)

## Original problem

Fix a prime p and let R be a C_p-Tambara functor for which every Weyl-group action on the values of R is trivial and p=0 in R(C_p/e). Writing K(R) for the algebraic K-theory spectrum of finitely generated projective R-modules, and writing tr:R(C_p/e)->R(C_p/C_p) for the transfer, the Mackey-to-idle comparison is already known to give K(R)[p^{-1}] equivalent to K^idle(R)[p^{-1}] and K_0(R) congruent to K_0^idle(R). Which precise product formula follows: is there an equivalence K(R)[p^{-1}] congruent to K(R(C_p/e) x R(C_p/C_p))[p^{-1}], or must the second factor instead be the geometric fixed-point quotient R(C_p/C_p)/im(tr), giving K(R)[p^{-1}] congruent to K(R(C_p/e) x (R(C_p/C_p)/im(tr)))[p^{-1}]?

[Section 3, Remark 3.5](https://arxiv.org/abs/2604.09954)

## Result

Both second factors give the same $C_p$-Tambara $K$-theory away from $p$.

Wisdom [arXiv:2604.09954v2, Remark 3.5](https://arxiv.org/html/2604.09954v2#S3), arbitrary $C_p$-Tambara functor $R$ with trivial Weyl actions on its values and $pR(C_p/e)=0$. Neither finiteness of the values nor vanishing of the transfer is required. The geometric quotient is the actual quotient of the idle algebra, and the unquotiented factor gives the same $K$-theory after inverting $p$. The $K_0$ statement is integral.

## Proof and verification

**Scope.** Wisdom [arXiv:2604.09954v2, Remark 3.5](https://arxiv.org/html/2604.09954v2#S3), arbitrary \(C_p\)-Tambara functor \(R\) with trivial Weyl actions on its values and \(pR(C_p/e)=0\). Neither finiteness of the values nor vanishing of the transfer is required. The geometric quotient is the actual quotient of the idle algebra, and the unquotiented factor gives the same \(K\)-theory after inverting \(p\). The \(K_0\) statement is integral.

Let \(A=R(C_p/e)\), \(B=R(C_p/C_p)\), \(r:B\to A\) be restriction and \(\tau:A\to B\) be transfer. Set \(I=\tau(A)\). The Frobenius relation says that \(I\) is an ideal of \(B\), and the double coset formula says \(r\tau=p\,\mathrm{id}_A=0\). As \(pA=0\), \(pI=0\), and
\[
 \tau(a)\tau(b)=\tau(a\,r\tau(b))=0 .
\]
In particular \(I^2=0\); no assumption about the characteristic of all of \(B\) is used.

## The two-idempotent idle algebra and its quotient

Order the two orbits as \(C_p/e,C_p/C_p\). An idle \(R\)-module has an \(A\)-module \(M_e\), a \(B\)-module \(M_G\), and restriction \(u:M_G\to M_e\) and transfer \(v:M_e\to M_G\), with
\[
 u(bm)=r(b)u(m),\quad v(r(b)n)=bv(n),\quad
 uv(n)=0,\quad v(a\,u(m))=\tau(a)m .
\tag{1}
\]
The last identity is the projection formula with the transfer coming from \(R\), not the transfer coming from \(M\). The other projection formula is the displayed linearity of \(v\). These relations, with unital actions and identity maps, give all the Green-module relations in the two-orbit case: the only proper subgroup inclusion is \(e<C_p\), the Weyl actions have been killed, and the sole proper double-coset composite is \(uv=0\). This also follows from the description via Dress pairings in [Chan–Wisdom, §2](https://arxiv.org/html/2508.14207#S2).

Equivalently the idle algebra is the Morita-context ring with additive matrix form
\[
 \nu_R=\begin{pmatrix}A&A\\ A&B\end{pmatrix}.
\]
The upper-right corner is \(a u\), and the lower-left corner is \(v a\), so \(B\) acts on the outside of either through \(r\). In multiplying the off-diagonal blocks, upper-right times lower-left is zero and lower-left times upper-right is \(\tau\) of the product in \(A\). These are associative Morita pairings, since \(r\tau=0\) and \(\tau\) is \(B\)-linear through \(r\). More explicitly, matrices \((a,b,c,d)\) and \((a',b',c',d')\) in row order multiply to
\[
 (aa',\ ab'+b\,r(d'),\ c a'+r(d)c',\ dd'+\tau(c b')) .
\]
Its modules are exactly (1) by reading the two corner idempotents and the images of the off-diagonal unit entries, so the presentation works also for nonconstant coefficients and arbitrary transfer.

The algebra epimorphism
\[
 \nu_R\ \longrightarrow\ A\times B/I,\qquad
 (a,b,c,d)\ \longmapsto\ (a,d\bmod I)
\]
has kernel \(J\) consisting of both off-diagonal corners together with \(I\) in the upper-orbit diagonal corner. Its square is contained in that copy of \(I\). Because \(r(I)=0\) and \(I^2=0\), \(J^3=0\). Each of its additive summands is killed by \(p\). This replaces the two vanishing off-diagonal composites of the constant cohomological case in the source's Lemma 4.1. The potentially nonzero composite \(vau\) is exhausted precisely by \(I\).

## Return to the exact categories and both formulas

For a left \(\nu_R\)-module \(M\), extension of scalars along the ring quotient is \(M/JM\). In the two corners this is
\[
 \bigl(M_e/(A\cdot u(M_G)),\quad M_G/v(M_e)\bigr). \tag{2}
\]
In the first corner, the entire upper-right block acts, giving the \(A\)-span of \(u(M_G)\). In the second corner, the lower-left block gives \(v(AM_e)=v(M_e)\), a \(B\)-submodule by (1), and the upper-orbit diagonal ideal adds \(I M_G\subseteq v(M_e)\), also by (1). Extension of scalars preserves finitely generated projectives and split exact sequences, so it induces the indicated map of \(K\)-theory spectra.

Apply the nilpotent \(p\)-torsion invariance of \(K\) stated in source Theorem 3.3 to \(J\) and to \(I\subset B\). The source Remark 3.5 already supplies the idle comparison. Hence the two canonical arrows pointing to the common geometric quotient give
\[
 K(R)[1/p]\ \xrightarrow{\simeq}\ K(A\times (B/I))[1/p]\
 \xleftarrow{\simeq}\ K(A\times B)[1/p].
\]
Both maps also induce isomorphisms in degree zero before localization. The proper second factor of the actual quotient on the right is \(B/I\); both possibilities in the remark are equivalent as \(K\)-theory spectra after inverting \(p\).

For clarity, the exact quotient functor is (2), not the evaluation map \(M\mapsto M_e\) on the lower orbit. In the simplest constant \(C_p\) example the latter on the two indecomposable projectives has ranks \((1,1)\) whereas the quotient-lower ranks are \((1,0)\), reflecting that evaluation and the quotient give different splittings. The distinction does not affect the asserted equivalence, which comes from the ring quotient and nilpotence.

## Source and priority

The author page lists [the article as a preprint](https://sites.google.com/view/noah-wisdom/researchcv). The current arXiv text still gives the two possibilities. Source Theorem 3.3 is the older Bass/Weibel nil-invariance input, and Lemma 4.1 treats constant coefficients with both composites already zero. [Chan–Wisdom, §5](https://arxiv.org/html/2508.14207#S5) gives geometric-fixed-point constructions and splitting in different hypotheses. [Chan–Gotliboym–Klang–Wisdom](https://arxiv.org/html/2608.11376) treats equivariant THH and does not identify the nonconstant idle quotient in the original comparison. Searching the exact remark, author pages, GitHub and Lean surfaced no same-contract proof of the general two-idempotent quotient.
