# bar compatibility without rigidity in perfect categories

**Independently checked answer**

## Original problem

Does there exist a symmetric monoidal 2-category U and a diagram A -> B, A -> C in CAlg(U) such that A, B, and C are rigid commutative algebras—meaning that their underlying associative algebras have a unit map with a right adjoint and a multiplication map with a right adjoint in the corresponding bimodule 2-category—and such that B and C are bar compatible over A but B \otimes_A C is not rigid? Here, for every X,Y in U, bar compatibility means that the relative tensor product (X \otimes B) \otimes_A (C \otimes Y), defined as the 2-colimit of its two-sided bar complex when it exists, exists and that the canonical assembly map (X \otimes B) \otimes_A (C \otimes Y) -> X \otimes (B \otimes_A C) \otimes Y is an isomorphism. Equivalently, must this bar-compatibility condition always force the commutative algebra B \otimes_A C to be rigid?

[Section 5.2](https://arxiv.org/abs/2506.22072)

## Result

bar compatibility without rigidity in perfect categories.

The witness separates the two conditions of Definition 5.9 for the
whole ambient $\mathcal U$, and in particular answers the localized existence
question for the displayed cospan. The original is Neuhauser, *Rigid algebras
and cospans*, [IMRN 2026 rnag095 §5.2 Def.5.9 and
Rem.5.10](https://doi.org/10.1093/imrn/rnag095), with the same statements in
[arXiv:2506.22072v2 §5.2](https://arxiv.org/html/2506.22072v2#S5.SS2).
Definition 3.1 specifies the unit and bimodule multiplication adjunctions.
Remark 5.10 phrases (1) globally for the ambient category; the proof below pays
this condition globally.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
