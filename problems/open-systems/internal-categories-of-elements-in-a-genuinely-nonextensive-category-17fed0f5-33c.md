# Internal categories of elements in a genuinely nonextensive category

[Read the full proof](../../proof-notes/2026-12-01/open-systems/internal-categories-of-elements-in-a-genuinely-nonextensive-category-17fed0f5-33c.md)

**Independently checked answer**

## Original problem

Does there exist a category E that is not extensive, together with a small category A and a pseudofunctor D:A -> Cat(E), such that E admits an internal category of elements of D in the following sense: for every arrow phi:A -> B in A, the pullback D_phi = D(A)_0 times_{D(phi)_0,D(B)_0,s} D(B)_1 exists; the iterated pullbacks D_{phi_1;...;phi_n} associated to every composable chain (phi_1,...,phi_n) in A exist; the coproducts D_0 = coproduct_{A in A_0} D(A)_0 and coproduct_{(phi_1,...,phi_n) in A_n} D_{phi_1;...;phi_n} exist and are disjoint for every n >= 1; and, writing D_1 = coproduct_{phi in A_1} D_phi and letting s,t:D_1 -> D_0 be induced by the source and target maps, each latter coproduct is isomorphic to the n-fold pullback D_1 times_t,s ... times_t,s D_1? In other words, find a genuinely non-extensive E in which precisely the pullbacks and disjoint coproducts needed for this construction commute as required, although E is not extensive overall.

[Section 6](https://arxiv.org/abs/2407.18971)

## Result

**Answer to yes.** Salja, [*Pseudocolimits of Small Filtered Diagrams of Internal Categories*, arXiv:2407.18971v1, §6 final paragraph, PDF p.223](https://arxiv.org/pdf/2407.18971v1#page=223), asks for an ambient category failing extensivity but satisfying the pullback/coproduct requirements for a particular diagram. Below the ambient category is pointed sets, the diagram is nonconstant, the index has a nonidentity arrow, and one fiber is nondiscrete. In fact every ordinary small category-valued pseudofunctor gives such a diagram by the same construction. This answers the existence of the category of elements with the exact specified comparison maps, which is earlier than imposing the internal fractions axioms.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
