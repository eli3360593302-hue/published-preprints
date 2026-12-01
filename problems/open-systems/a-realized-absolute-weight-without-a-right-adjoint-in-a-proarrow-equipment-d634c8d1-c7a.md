# A realized absolute weight without a right adjoint in a proarrow equipment

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-realized-absolute-weight-without-a-right-adjoint-in-a-proarrow-equipment-d634c8d1-c7a.md)

**Independently checked answer**

## Original problem

Let E:K→M be an arbitrary proarrow equipment, meaning a pseudofunctor between bicategories that is bijective on objects, locally fully faithful, and sends every 1-morphism f of K to a 1-morphism f_* of M having a right adjoint f^*. For objects M,J,A of K, a weight is a 1-morphism W:M→J in M; for f:J→A in K, its W-weighted colimit W⋆f:M→A is absolute when, for every 1-morphism g:A→B in K, g preserves W⋆f. If W is a weight such that its W-weighted colimits are absolute, must W have a right adjoint in M? Equivalently, does every object A of K that has all absolute weighted colimits necessarily satisfy Cauchy completeness, i.e. must every left-adjoint 1-morphism Φ:D→A in M be representable by a 1-morphism D→A of K?

[Remark A.34](https://arxiv.org/abs/2405.07873)

## Result

If “absolute weight” is defined by preservation of all its existing colimits, then the converse of the stated object implication also fails. For that interpretation use the same ordered hom-set {0<1} in a second one-object equipment, with maximum as tensor and identity 0. Again K contains only the identity. The only left adjoint 1-cell is 0, since a counit W∨V≤0 requires both W=V=0, and hence the object is Cauchy complete. For W=1 the right lifting of id* does not exist: W∨h=1 cannot map to 0 for any test h. This weight satisfies the preservation-of-existing-colimits definition vacuously, but its colimit is missing. The main counterexample above has an actual absolute colimit and does not rely on this convention.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
