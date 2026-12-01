# Induction preserves the Greenlees–May splitting

[Read the full proof](../../proof-notes/2026-12-01/quantum-information/induction-preserves-the-greenlees-may-splitting-2b4e8cee-996.md)

**Independently checked answer**

## Original problem

Let G be a finite group, let H <= G, and let R be a commutative H-Green functor. For an H-Green functor S, write its subgroups as {L_p}, ordered so that L_p <= L_q implies p <= q, and say that S satisfies the K-theory Greenlees--May splitting if there is an equivalence of algebraic K-theory spectra K(S) ~= direct sum_p K(Phi^{L_p}(S)_theta[W_H(L_p)]), where Phi^{L_p}(S) is the L_p-geometric-fixed-point ring, W_H(L_p)=N_H(L_p)/L_p is its Weyl group, and Phi^{L_p}(S)_theta[W_H(L_p)] is the twisted group ring for the Weyl action theta. The underlying G-Mackey functor Ind_H^G R is defined on a finite G-set X by (Ind_H^G R)(X)=R(res_H^G X), and it has the lax-monoidally induced G-Green functor structure. If R satisfies the K-theory Greenlees--May splitting, does this G-Green functor Ind_H^G R also satisfy the K-theory Greenlees--May splitting?

[Section 5.2, after Corollary 5.31](https://arxiv.org/abs/2508.14207v1)

## Result

Every finite group $G$, every subgroup $H\le G$, and every commutative $H$-Green functor $R$ in the sense of Chan–Wisdom Definition 2.10. This answers the unnumbered expectation immediately after Corollary 5.31 of [arXiv:2508.14207v1, §5.2](https://arxiv.org/html/2508.14207v1#S5.SS2), with splitting meant as existence of the equivalence of spectra from Definition 5.26. In fact the property is equivalent for $R$ and its induction. No assumption on the coefficient characteristic, Noetherianity, normality of $H$, or existence of a Tambara structure is needed.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
