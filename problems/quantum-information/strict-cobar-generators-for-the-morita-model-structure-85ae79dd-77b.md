# Strict cobar generators for the Morita model structure

**Independently checked answer**

## Original problem

Fix a ground field k. Let dgCat' be the full subcategory of small k-linear dg categories consisting of those without zero objects, together with the one-object dg category 0 having only the zero morphism, and let dgCat'_Mor be its left Bousfield localization at Morita equivalences (dg functors inducing equivalences of derived categories). Let ptdCoa*_Mor be the category of pointed curved coalgebras with a final object, with cofibrations the injections and weak equivalences the morphisms whose cobar construction is a Morita equivalence, and let Ω: ptdCoa*_Mor → dgCat'_Mor be the cobar functor. For every generating acyclic cofibration j: D → D' in dgCat'_Mor, does there exist a morphism u: C → C' in ptdCoa*_Mor such that j = Ω(u)?

[Section 6](https://arxiv.org/abs/2211.08118)

## Result

For every field $k$, in precisely Holstein–Lazarev's model category $\mathsf{dgCat}'_{\rm Mor}$, there is a set of generating acyclic cofibrations each strictly equal to $\Omega(u)$ for a Morita acyclic cofibration $u$ of pointed curved coalgebras. One can use $u=B(j)$ on all the arrows of any starting generating set $J$. Each starting arrow is a retract of a single pushout of its new generator. The literal stronger reading, requiring every member of every possible generating set to be strictly a cobar arrow, is false over every field. The example below is a nonidentity acyclic cofibration with domain not even isomorphic to a cobar object. These conclusions answer the source's operative reading and the card's universal reading in one artifact.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
