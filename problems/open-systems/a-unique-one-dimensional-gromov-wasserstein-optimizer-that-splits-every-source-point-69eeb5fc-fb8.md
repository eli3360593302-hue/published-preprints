# A unique one-dimensional Gromov–Wasserstein optimizer that splits every source point

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-unique-one-dimensional-gromov-wasserstein-optimizer-that-splits-every-source-point-69eeb5fc-fb8.md)

**Independently checked answer**

## Original problem

Does there exist a pair of compactly supported, centered probability measures mu,nu in P(R), with mu absolutely continuous with respect to one-dimensional Lebesgue measure, such that for the squared-distance Gromov--Wasserstein problem min_{pi in Pi(mu,nu)} int_{R x R} int_{R x R} | |x-x'|^2-|y-y'|^2 |^2 d pi(x,y) d pi(x',y'), no optimal coupling pi is induced by a measurable map T:R->R (that is, pi=(id,T)_#mu), while every optimal coupling is supported on the union of two graphs--either the graphs of two measurable maps from R to R, or a graph and an anti-graph (the graph of a measurable map from the target to the source)?

[Section 3.3.1, Adversarial computation of non-monotone optimal correspondence plans](https://arxiv.org/abs/2210.11945v3)

## Result

This gives a centered, symmetric compact target. It is absolutely continuous since each branch $y=\pm\sqrt{x^2-1}$ on each interval has a Lipschitz inverse $x=\pm\sqrt{1+y^2}$ on its image. For smooth densities, replace each uniform component by a symmetric $C^\infty$ probability bump with compact support strictly inside its interval and symmetric about the same midpoint. The proof below then applies unchanged. Each branch of the target pushforward is a smooth diffeomorphism on a neighborhood of the corresponding bump support, so the target also has a $C^\infty$ density.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
