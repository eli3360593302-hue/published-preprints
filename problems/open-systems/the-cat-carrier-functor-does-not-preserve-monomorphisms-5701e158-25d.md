# The Cat♯ carrier functor does not preserve monomorphisms

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-cat-carrier-functor-does-not-preserve-monomorphisms-5701e158-25d.md)

**Independently checked answer**

## Original problem

Let Cat♯ be the category whose objects are small categories and whose morphisms F: C ⇸ D are retrofunctors: a function F: Ob(C) → Ob(D) together with functions F_c^♯: D[Fc] → C[c] for every c ∈ Ob(C), where C[c] denotes the set of morphisms with domain c, such that F_c^♯(id_Fc)=id_c, F(cod(F_c^♯g))=cod(g), and F_c^♯g then F_(cod(F_c^♯g))^♯h=F_c^♯(g then h) for all composable g and h. Let U: Cat♯ → Poly send a category C to its carrier polynomial U(C)=sum_{c ∈ Ob(C)} y^{C[c]} and a retrofunctor F to its corresponding lens U(F): U(C) → U(D). Is every monomorphism F in Cat♯ such that U(F) is a monomorphism in Poly—equivalently, is F injective on objects and, for every c ∈ Ob(C), is F_c^♯: D[Fc] → C[c] surjective?

[Chapter 9](https://arxiv.org/abs/2312.00990)

## Result

A finite counterexample to the original universal assertion for all small categories. The source has two objects and four arrows, and the target has the same two objects and three arrows.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
