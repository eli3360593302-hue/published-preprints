# Sambin basic-pair morphisms and compatible polarity relations have different hom-set sizes

[Read the full proof](../../proof-notes/2026-12-01/open-systems/sambin-basic-pair-morphisms-and-compatible-polarity-relations-have-different-hom-set-siz-5da9709a-aa5.md)

**Independently checked answer**

## Original problem

Working classically and setting aside Sambin's foundational convention concerning “set,” let A=(A^-,A^+,A) and B=(B^-,B^+,B) be arbitrary polarities (hence Sambin basic pairs). Do the equivalence classes, under Sambin's more liberal equality, of Sambin basic-pair morphisms from A to B correspond bijectively to the compatible relations R⊆A^-×B^+ that are morphisms A→B in Pol; explicitly, to those R satisfying cl_A R^downarrow=R^downarrow=R^downarrow cl^B, where cl_A=A^downarrow A^uparrow and cl^B=B^uparrow B^downarrow?

[Section 8](https://arxiv.org/abs/2408.09080)

## Result

For clarity the exact count is 50. With three full rows there is one relation, and exactly two full rows are impossible. With exactly one full row the remaining two are both empty or both have the same single entry. This gives 3·(1+3)=12. With no full row there are 4³ choices of an empty row or a single entry in each row. A forbidden column with exactly two entries is chosen in three ways, its two occupied rows in three ways, and the unused row has three options avoiding that column. Two columns cannot both have two entries when each row has at most one. This leaves 4³−27=37. The sum is 50. This also exhibits the structural difference: the relation with exactly two marks in one row has a perfectly legal basic-pair square but fails Galois closure on the target side.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
