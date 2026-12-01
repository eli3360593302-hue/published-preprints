# Retract closure of an accessible full image is an accessible full image

[Research question card](../../../problems/open-systems/retract-closure-of-an-accessible-full-image-is-an-accessible-full-image-8070f643-56d.md)

## Original problem

For every accessible functor F:C→K between accessible categories, let L be the full subcategory of K whose objects are F(C) for C in C, and let \widetilde{L} be its split idempotent completion; equivalently, since all idempotents split in the accessible category K, \widetilde{L} is the full subcategory of K consisting of retracts of objects of L. Must there exist an accessible category M and an accessible functor G:M→K such that the full image of G is exactly \widetilde{L}?

[Section 2](https://arxiv.org/abs/0708.2185)

## Result

Use G=e_a∘pr₂:M→K. This composite is accessible. From any object of M, the arrows θi and rθ⁻¹ exhibit G(c,A,B,i,r,θ)=A as a retract of F(c). Conversely, if A is a retract of F(c), its specified retraction gives an object of M with B=F(c) and θ=id, so the actual object A occurs in the image. Thus the full image of G is precisely the desired full subcategory of K, on the nose at the level of objects. Full image here is the full subcategory on object images, as in the source; no fullness assertion about G on morphisms is required.

## Proof and verification

Jiří Rosický, [*On combinatorial model categories*, arXiv:0708.2185 §2](https://arxiv.org/html/0708.2185#S2), question immediately following Lemma 2.5. For every accessible F:C→K between accessible categories, the full subcategory of K on retracts of objects F(c) is the full image of an accessible functor. No local presentability, extra closure of that full subcategory, or large cardinal principle is needed.

## A finite diagram category presents the witnesses

Let R be the finite walking retraction. Its objects are a and b, with arrows i:a→b and r:b→a satisfying ri=id_a. Its only other nonidentity composite is the idempotent ir:b→b. A functor R→K thus specifies objects A,B and actual maps A→B→A with composite id_A. Let e_a,e_b:K^R→K be evaluation.

The ordinary functor category K^R is accessible by Adámek–Rosický, *Locally Presentable and Accessible Categories*, Theorem 2.39, also stated as Proposition 4.5 in [Low, *The heart of a combinatorial model category*](https://www.tac.mta.ca/tac/volumes/31/2/31-02.pdf). Evaluation is accessible, since filtered colimits that exist in K are computed pointwise in this diagram category. The assertion here is qualitative accessibility; we need no claim identifying the presentable objects at an arbitrarily fixed cardinal.

Form the pseudopullback of F:C→K and e_b:K^R→K. Call it M. Concretely its objects are
\[
 (c,A,B,i,r,\theta),\qquad ri=1_A,\quad \theta:B\xrightarrow{\;\sim\;}F(c).
\]
Morphisms are maps in C and in the diagram category commuting with θ; there is no demand that i or r come from an arrow in C. This category is accessible and its two projections are accessible by the ordinary pseudopullback theorem for accessible categories and accessible functors (Makkai–Paré §5.1.6, the theorem used in proof of Rosický's Lemma 2.6). Equivalently one may choose an accessibility cardinal at which both maps preserve the directed colimits, which the coherent triples construct componentwise.

Use G=e_a∘pr₂:M→K. This composite is accessible. From any object of M, the arrows θi and rθ⁻¹ exhibit G(c,A,B,i,r,θ)=A as a retract of F(c). Conversely, if A is a retract of F(c), its specified retraction gives an object of M with B=F(c) and θ=id, so the actual object A occurs in the image. Thus the full image of G is precisely the desired full subcategory of K, on the nose at the level of objects. Full image here is the full subcategory on object images, as in the source; no fullness assertion about G on morphisms is required.

Since every idempotent splits in an accessible category, the retract closure realizes the split-idempotent completion of the original full image inside K. The construction also answers the frequently used special case of retracts of free factorization maps in an accessible arrow category: use that arrow category as K, so both splitting morphisms are commuting squares.

## Source and earlier results

Rosický's Lemma 2.5 gives the weaker cone-reflectivity statement and his Example 3.5 encodes split monomorphisms of Pos by their section data. The proof above retains both endpoints and both arrows, and pulls back at the endpoint required to belong to F's image before evaluating the retract endpoint. The general Makkai–Paré limit theorem and the functor-category accessibility theorem are earlier ingredients. Accessible images of monos or general subobjects have different hypotheses; they do not by themselves give exact full images of the retract closure. The later *Lifting accessible model structures* (arXiv:1802.09889, §3) uses retract closures associated with algebraic weak factorization systems; exact-title, author, retract/pseudopullback and Lean/GitHub searches found no prior same-scope conclusion for arbitrary F in this pass.
