# The Cat♯ carrier functor does not preserve monomorphisms

[Research question card](../../../problems/open-systems/the-cat-carrier-functor-does-not-preserve-monomorphisms-5701e158-25d.md)

## Original problem

Let Cat♯ be the category whose objects are small categories and whose morphisms F: C ⇸ D are retrofunctors: a function F: Ob(C) → Ob(D) together with functions F_c^♯: D[Fc] → C[c] for every c ∈ Ob(C), where C[c] denotes the set of morphisms with domain c, such that F_c^♯(id_Fc)=id_c, F(cod(F_c^♯g))=cod(g), and F_c^♯g then F_(cod(F_c^♯g))^♯h=F_c^♯(g then h) for all composable g and h. Let U: Cat♯ → Poly send a category C to its carrier polynomial U(C)=sum_{c ∈ Ob(C)} y^{C[c]} and a retrofunctor F to its corresponding lens U(F): U(C) → U(D). Is every monomorphism F in Cat♯ such that U(F) is a monomorphism in Poly—equivalently, is F injective on objects and, for every c ∈ Ob(C), is F_c^♯: D[Fc] → C[c] surjective?

[Chapter 9](https://arxiv.org/abs/2312.00990)

## Result

A finite counterexample to the original universal assertion for all small categories. The source has two objects and four arrows, and the target has the same two objects and three arrows.

## Proof and verification

Original: Nelson Niu and David I. Spivak, *Polynomial Functors: A Mathematical Theory of Interaction*, arXiv:2312.00990 latest PDF, Chapter 9, open question 13, printed p. 351 (PDF page 362). https://arxiv.org/pdf/2312.00990#page=362. The book asks whether every monic retrofunctor has a monic carrier in Poly. Its Proposition 5.18 gives the two required conditions for a carrier monomorphism.

**Scope.** A finite counterexample to the original universal assertion for all small categories. The source has two objects and four arrows, and the target has the same two objects and three arrows.

Let D be the walking arrow a:0→1 and C the walking isomorphism with arrows a:0→1 and a^{-1}:1→0. Write j:D→C for inclusion. Define F:C⇸D to be identity on objects and to lift each D-arrow by j. Because j is an identity-on-objects functor, the identity, codomain and composition axioms for retrofunctors all hold.

## Why F is monic in Cat♯

Let G,H:T⇸C be any two retrofunctors with FG=FH. They have the same object map π:T→{0,1} and the same lift of a at every object of π^{-1}(0). For a given y over 1 write u:y→x for the G-lift of a^{-1}. The codomain axiom puts x over 0. Let w:x→y be the G-lift of a at x. Both equalities wu=1_y and uw=1_x follow from the composition and identity axioms, so w is an isomorphism with inverse u. As the lift of a at x agrees for H, H also lifts a there to this same w with codomain y. The H-lift of a^{-1} at y must be the inverse of w by the same axioms. Hence it is u. This resolves every y over 1, including for arbitrary T and arbitrary object map π; any empty fiber causes no additional condition. All lifts now agree, so G=H.

## Why the carrier fails to be monic

At object 1 the function on directions has domain D[1]={1_1} and codomain C[1]={1_1,a^{-1}}, with image {1_1}. This fails the direction surjectivity in Proposition 5.18. Equivalently, from the polynomial y^{\{0,1\}} take two lenses into U(C) at position 1 agreeing on 1_1 but differing on a^{-1}. They become equal after U(F).

## General comparison and the precise use of category epimorphisms

For any identity-on-objects functor j:D→C, the corresponding F:C⇸D is monic in all of Cat♯ iff j is epic in Cat.

Suppose j is epic and FG=FH. Let π be the common object map of G,H on T. Build a small category with objects c∈Ob C and an arrow c→c' given by a family of arrows in T, one for every x∈π^{-1}(c), starting at x and ending in π^{-1}(c'). Compose families by following the arrow from each endpoint. The lifts package G,H into two functors C→this category, each identity on objects, that agree after j. Epicity makes the families equal. Conversely, for any U,V:C→Z with Uj=Vj the object maps agree. Make T with objects c∈Ob C and Hom_T(c,c')=Hom_Z(Uc,Uc') using Z-composition. Each of U,V determines a retrofunctor T⇸C identity on objects by simply lifting an arrow to its U- or V-image with the tagged endpoints in T. The composites with F agree. Monicity of F therefore gives U=V. In the explicit example, j is epic by uniqueness of inverses.

The original Proposition 8.67 identifies the opposite of the bijective-on-objects subcategory, but that fact by itself shows cancellation only among test maps in that subcategory. The argument above pays cancellation against arbitrary retrofunctors, as required by Chapter 9. The exact source question is also present in the public Topos Institute book PDF, https://toposinstitute.github.io/poly/poly-book.pdf#page=363 (pagination may differ). The Cambridge publisher preview for the category-properties chapter https://www.cambridge.org/core/books/abs/polynomial-functors/categorical-properties-of-polynomial-comonoids/5A65790DB1075ABFFDFC4519DFF2A991 and the later same-author preprint *Comonads as spaces*, https://arxiv.org/abs/2607.15091, were checked for nearby carrier-functor results. Those results about categories for a fixed Set-comonad or other forgetful functors do not imply the claimed cancellation in Cat♯. Searches by exact book question and retrofunctor/cofunctor synonyms, as well as public code references, did not locate this answer.
