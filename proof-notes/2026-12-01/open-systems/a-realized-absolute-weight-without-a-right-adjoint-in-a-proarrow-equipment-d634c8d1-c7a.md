# A realized absolute weight without a right adjoint in a proarrow equipment

[Research question card](../../../problems/open-systems/a-realized-absolute-weight-without-a-right-adjoint-in-a-proarrow-equipment-d634c8d1-c7a.md)

## Original problem

Let E:K→M be an arbitrary proarrow equipment, meaning a pseudofunctor between bicategories that is bijective on objects, locally fully faithful, and sends every 1-morphism f of K to a 1-morphism f_* of M having a right adjoint f^*. For objects M,J,A of K, a weight is a 1-morphism W:M→J in M; for f:J→A in K, its W-weighted colimit W⋆f:M→A is absolute when, for every 1-morphism g:A→B in K, g preserves W⋆f. If W is a weight such that its W-weighted colimits are absolute, must W have a right adjoint in M? Equivalently, does every object A of K that has all absolute weighted colimits necessarily satisfy Cauchy completeness, i.e. must every left-adjoint 1-morphism Φ:D→A in M be representable by a 1-morphism D→A of K?

[Remark A.34](https://arxiv.org/abs/2405.07873)

## Result

If “absolute weight” is defined by preservation of all its existing colimits, then the converse of the stated object implication also fails. For that interpretation use the same ordered hom-set {0<1} in a second one-object equipment, with maximum as tensor and identity 0. Again K contains only the identity. The only left adjoint 1-cell is 0, since a counit W∨V≤0 requires both W=V=0, and hence the object is Cauchy complete. For W=1 the right lifting of id* does not exist: W∨h=1 cannot map to 0 for any test h. This weight satisfies the preservation-of-existing-colimits definition vacuously, but its colimit is missing. The main counterexample above has an actual absolute colimit and does not rely on this convention.

## Proof and verification

Yuki Imamura, [arXiv:2405.07873v3, Remark A.34](https://arxiv.org/html/2405.07873#A1.SS4), asks whether the converse of Proposition A.30 for enriched profunctors carries over to general proarrow equipments. It does not. The weight below has an existing absolute colimit and all of its weighted colimits are absolute.

## Equipment and weight

Let M be the strict one-object 2-category associated to the ordered monoid {0<1} under minimum, with identity 1. Its two 1-cells are 0 and 1, and a 2-cell a→b exists precisely when a≤b, uniquely. Let K be the terminal 2-category on the same object and include its identity as 1 in M. This meets the original axioms: the functor is bijective on objects, locally fully faithful (the endomorphism set of 1 is a singleton), and the sole vertical arrow, the identity, has its identity right adjoint. No tabulation or enriched Yoneda object is part of these axioms.

Take W=0. The only vertical diagram is f=id. In the original definition, the W-colimit of f is a vertical arrow whose conjoint is the right Kan lifting of f* through W. For every test 1-cell h∈{0,1}, there is a unique 2-cell W∘h→f*, because min(0,h)=0≤1; there is also a unique 2-cell h→1. The cell 0∘1→1 therefore exhibits the right lifting as 1. This is exactly the conjoint of id, so the W-weighted colimit of the only diagram exists. The only morphism along which preservation needs checking is id, which preserves its universal cell. Thus the exhibited colimit is absolute and every W-colimit in the equipment is absolute. For a right adjoint V, the unit would require 1≤V∘0=0, impossible.

## The object formulation

The implication “has all absolute weighted colimits ⇒ Cauchy complete” already follows in the full generality of Proposition A.33 and A.30. The above example refutes the converse of A.30 itself and so directly answers the open weight assertion. The two formulations need not be treated as logically equivalent: the object in the above example happens to be Cauchy complete and to have all weighted colimits.

If “absolute weight” is defined by preservation of all its existing colimits, then the converse of the stated object implication also fails. For that interpretation use the same ordered hom-set {0<1} in a second one-object equipment, with maximum as tensor and identity 0. Again K contains only the identity. The only left adjoint 1-cell is 0, since a counit W∨V≤0 requires both W=V=0, and hence the object is Cauchy complete. For W=1 the right lifting of id* does not exist: W∨h=1 cannot map to 0 for any test h. This weight satisfies the preservation-of-existing-colimits definition vacuously, but its colimit is missing. The main counterexample above has an actual absolute colimit and does not rely on this convention.

## Source check

The author's later *Notes on proarrow equipments*, Remark 1.34, [author copy](https://yuki-imamura.gitlab.io/files/proarrow_equipment.pdf#page=11), still repeats the issue for general equipments. Street's theorem and the newer [*Absolute Colimits*](https://doi.org/10.1007/s10485-026-09847-1) concern enriched module settings with enough targets; the one-object equipment is not covered by those converses. Exact-source, author, successor and Lean/GitHub searches located no same-scope explicit answer on this pass.
