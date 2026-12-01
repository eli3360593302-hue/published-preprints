# Retract closure of an accessible full image is an accessible full image

[Read the full proof](../../proof-notes/2026-12-01/open-systems/retract-closure-of-an-accessible-full-image-is-an-accessible-full-image-8070f643-56d.md)

**Independently checked answer**

## Original problem

For every accessible functor F:C→K between accessible categories, let L be the full subcategory of K whose objects are F(C) for C in C, and let \widetilde{L} be its split idempotent completion; equivalently, since all idempotents split in the accessible category K, \widetilde{L} is the full subcategory of K consisting of retracts of objects of L. Must there exist an accessible category M and an accessible functor G:M→K such that the full image of G is exactly \widetilde{L}?

[Section 2](https://arxiv.org/abs/0708.2185)

## Result

Use G=e_a∘pr₂:M→K. This composite is accessible. From any object of M, the arrows θi and rθ⁻¹ exhibit G(c,A,B,i,r,θ)=A as a retract of F(c). Conversely, if A is a retract of F(c), its specified retraction gives an object of M with B=F(c) and θ=id, so the actual object A occurs in the image. Thus the full image of G is precisely the desired full subcategory of K, on the nose at the level of objects. Full image here is the full subcategory on object images, as in the source; no fullness assertion about G on morphisms is required.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
