# Induction preserves the Greenlees–May splitting

[Research question card](../../../problems/quantum-information/induction-preserves-the-greenlees-may-splitting-2b4e8cee-996.md)

## Original problem

Let G be a finite group, let H <= G, and let R be a commutative H-Green functor. For an H-Green functor S, write its subgroups as {L_p}, ordered so that L_p <= L_q implies p <= q, and say that S satisfies the K-theory Greenlees--May splitting if there is an equivalence of algebraic K-theory spectra K(S) ~= direct sum_p K(Phi^{L_p}(S)_theta[W_H(L_p)]), where Phi^{L_p}(S) is the L_p-geometric-fixed-point ring, W_H(L_p)=N_H(L_p)/L_p is its Weyl group, and Phi^{L_p}(S)_theta[W_H(L_p)] is the twisted group ring for the Weyl action theta. The underlying G-Mackey functor Ind_H^G R is defined on a finite G-set X by (Ind_H^G R)(X)=R(res_H^G X), and it has the lax-monoidally induced G-Green functor structure. If R satisfies the K-theory Greenlees--May splitting, does this G-Green functor Ind_H^G R also satisfy the K-theory Greenlees--May splitting?

[Section 5.2, after Corollary 5.31](https://arxiv.org/abs/2508.14207v1)

## Result

Every finite group $G$, every subgroup $H\le G$, and every commutative $H$-Green functor $R$ in the sense of Chan–Wisdom Definition 2.10. This answers the unnumbered expectation immediately after Corollary 5.31 of [arXiv:2508.14207v1, §5.2](https://arxiv.org/html/2508.14207v1#S5.SS2), with splitting meant as existence of the equivalence of spectra from Definition 5.26. In fact the property is equivalent for $R$ and its induction. No assumption on the coefficient characteristic, Noetherianity, normality of $H$, or existence of a Tambara structure is needed.

## Proof and verification

**Scope.** Every finite group \(G\), every subgroup \(H\le G\), and every commutative \(H\)-Green functor \(R\) in the sense of Chan–Wisdom Definition 2.10. This answers the unnumbered expectation immediately after Corollary 5.31 of [arXiv:2508.14207v1, §5.2](https://arxiv.org/html/2508.14207v1#S5.SS2), with splitting meant as existence of the equivalence of spectra from Definition 5.26. In fact the property is equivalent for \(R\) and its induction. No assumption on the coefficient characteristic, Noetherianity, normality of \(H\), or existence of a Tambara structure is needed.

## Geometric fixed-point rings, with the action retained

Let \(S=\operatorname{Ind}_H^G R\), where induction of the underlying Mackey functor is Definition 2.25. Thus for a finite \(G\)-set \(X\) the value is \(R(X|_H)\), and covariant maps are transfers along the corresponding \(H\)-maps. Use the usual geometric fixed-point ring at \(K\le G\),
\[
\Phi^K S=S(G/K)/\sum_{L<K}\operatorname{im}\big(\operatorname{Tr}_{L}^{K}\big).
\]
The additive subgroup in the denominator is an ideal by Frobenius reciprocity and is preserved by \(N_G(K)\). In a cyclic \(p\)-group the sum equals the image of the transfer from the maximal proper subgroup when \(K\ne 1\), by transitivity, agreeing with the source's Lemma 5.9 and Notation 5.10. The same convention is used for \(R\) with ambient group \(H\).

A representative \(g\) of an \(H\)-orbit of \(G/K\) gives the coordinate \(R(H/J_g)\), where \(J_g=H\cap gKg^{-1}\) and the orbit identification sends \(hJ_g\) to \(hgK\). Each coordinate can be handled separately: a source element supported on a single \(H\)-orbit of \(G/L\) transfers into its single image orbit of \(G/K\). If \(J_g<gKg^{-1}\), choose \(L=g^{-1}J_g g<K\). The \(H\)-orbit through \(gL\) maps isomorphically to the orbit through \(gK\). Thus every element supported in the latter coordinate is a proper transfer.

For the remaining coordinates \(K_g=gKg^{-1}\le H\). For any proper \(L<K\), an \(H\)-orbit above this coordinate has a representative \(gkL\) for some \(k\in K\). Indeed if \(xK\) is in the orbit of \(gK\), write \(x=hgk\) and change the orbit representative by \(h^{-1}\). Its stabilizer is \(gkLk^{-1}g^{-1}<K_g\), and the orbit projection is the standard quotient map under the indicated identifications. Every proper \(J<K_g\) is obtained by taking \(L=g^{-1}Jg\) and the representative \(gL\). Consequently the transfer denominator is exactly the product of the full nonsurviving coordinates and of the indicated proper-transfer ideals on the remaining coordinates. If any of those quotient rings is zero, that coordinate can be kept as zero.

The surviving indices can be written \(X_K=(H\backslash G)^K\), fixed left cosets under right multiplication. We obtain a product description, with actual transport on the factors, by
\[
\Phi^K S=\prod_{Hg\in X_K}\Phi^{K_g}R.
\]
For a choice \(n\in N_G(K)\) the left Weyl action is given by the covariant isomorphism of \(G/K\) sending \(xK\) to \(xn^{-1}K\), which permutes the surviving indices by \(Hg\mapsto Hgn^{-1}\). The choice of representative in \(Hg\) changes the coefficient identification by the corresponding \(H\)-conjugation. At a fixed \(Hg\), transport agrees exactly with the Weyl action of \(gng^{-1}\) at \(K_g\): in coordinates \(H/K_g\) the isomorphism sends \(hK_g\) to \(h(gng^{-1})^{-1}K_g\).

The \(W_G(K)=N_G(K)/K\)-orbits of \(X_K\) are in bijection with the \(H\)-conjugacy classes of subgroups of \(H\) that are \(G\)-conjugate to \(K\). Indeed \(Hg'\) and \(Hg\) are in the same Weyl orbit if and only if \(g'=hgn\) for \(h\in H,n\in N_G(K)\), equivalently \(K_{g'}=hK_g h^{-1}\). The stabilizer of \(Hg\) is isomorphic to \(W_H(K_g)\): the conjugation \(n\mapsto gng^{-1}\) takes \(N_G(K)\cap g^{-1}Hg\) onto \(N_H(K_g)\) and takes its subgroup \(K\) onto \(K_g\).

## Morita equivalence of the twisted group rings

For a ring \(A\) written as a finite product indexed by \(X\), suppose \(W\) acts by ring automorphisms \(\theta\) permuting the coordinates. In the twisted group ring \(A_\theta[W]\), the sum of the coordinate identities over each \(W\)-orbit is a central idempotent, and these idempotents decompose the ring into the corresponding orbit blocks. In a nonzero orbit block \(B\), choose \(x\) in the orbit and put \(e=1_{A_x}\) as a coordinate idempotent. For a group basis element \([w]\),
\[
 e a[w] e=e a \theta(w)(e)[w].
\]
This vanishes unless \(w\) fixes \(x\); if \(w\) does fix \(x\), the coefficient ranges over \(A_x\). This identifies the corner \(eBe\), including its product, with \((A_x)_{\theta|_{W_x}}[W_x]\). The idempotent is full: conjugating \(e\) by the group units gives the other coordinate idempotents, whose sum is \(1_B\). Full-corner Morita equivalence therefore identifies the module categories, and restricts to an exact equivalence on finitely generated projectives. An all-zero orbit contributes zero to \(K\)-theory, including the case \(X=\varnothing\).

Apply this to \(A=\Phi^K S\). The actual factor action and stabilizer from the previous section give
\[
 K\big((\Phi^K S)_\theta[W_G(K)]\big)
 \simeq
 \bigoplus_{[J]_H:\,J\sim_G K}
 K\big((\Phi^J R)_\theta[W_H(J)]\big).
\]
Each \(H\)-conjugacy class of subgroups belongs to exactly one \(G\)-conjugacy class, so summing over \([K]_G\) identifies the two full splitting sums as spectra.

Finally, [Wisdom, arXiv:2505.08066v2, Theorem F/Proposition 5.4](https://arxiv.org/html/2505.08066v2#S5) is the equivalence \(R\text{-Mod}\simeq S\text{-Mod}\) for any \(H\)-Green functor; here his coinduction is the Green structure on the Mackey induction in the source, as explained by both papers. This induces \(K(R)\simeq K(S)\) because the projective compact objects in the module category are the finitely generated projectives. For this identification, the finite sums of modules free on finite orbits are compact projectives by the free-evaluation adjunction and the pointwise filtered colimit property for modules. They generate, and a compact projective is a retract of a finite sum of them, by splitting a free surjection and factoring the section through a finite subsum. The exact structures agree under the equivalence. Compose the \(K\)-theory and splitting-sum equivalences with any splitting for \(R\) to get one for \(S\). The same composition in reverse gives the converse.

## Prior scope

The original §5.2 shows the \(K\)-theory splitting for the Green meadows in Proposition 5.30 under its characteristic hypothesis, and explicitly leaves the general induction claim as an expectation. Wisdom's Theorem F supplies the left side, while the needed right side comes from the proper-transfer quotient followed by the full-corner calculation with the surviving Weyl actions. Bouc–Dell'Ambrogio–Martos [A general Greenlees–May splitting principle](https://www.uni-muenster.de/FB10/mjm/vol_18/mjm_vol_18_09.pdf), Theorem A, identifies module categories after inverting the group order. Its hypotheses are not needed in the proof here. The part added here is the integral transfer/Weyl-orbit calculation on twisted rings that the original paper singles out. The checked arXiv and author entries, indexed GitHub and Lean results, and Wisdom's subsequent work brought no same-range resolved instance. This is a mathematical proof of the existence-of-equivalence assertion rather than a calculation of a specified splitting map or of a filtered equivariant spectrum.
