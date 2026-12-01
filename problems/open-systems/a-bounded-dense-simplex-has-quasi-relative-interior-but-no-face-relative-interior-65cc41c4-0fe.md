# A bounded dense simplex has quasi-relative interior but no face relative interior

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-bounded-dense-simplex-has-quasi-relative-interior-but-no-face-relative-interior-65cc41c4-0fe.md)

**Independently checked answer**

## Original problem

Let X be any real topological vector space and C any nonempty convex subset of X, with all closures taken in X. For x in C, set cone(C-x) = {t(c-x): t >= 0, c in C} and define qri C = {x in C: the closure of cone(C-x) is a linear subspace of X}. Let F_min(x,C) be the intersection of all faces of C containing x, where a face is a convex subset F of C such that y,z in C and (1-t)y+tz in F for some t in (0,1) imply y,z in F. Define fri C = {x in C: C is contained in the closure of F_min(x,C)}. Every nonempty convex subset of a separable Banach space is known to have nonempty fri C. Does qri C != empty imply fri C != empty for every such X and C; that is, must there exist x in C whose minimal face has closure containing C whenever qri C is nonempty?

[Section 3.2, Nonemptiness of the face relative interior; Conjecture 3.7](https://arxiv.org/abs/2309.06699v2)

## Result

Díaz Millán–Roshchina's unrestricted conjecture is false even for a bounded convex subset of the separable real Hilbert space $\ell^2$, with its norm topology. In the example every point lies in the quasi-relative interior and no point lies in the face relative interior.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
