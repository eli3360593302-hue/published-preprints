# Three-period sums do not identify an AR(4) process

[Read the full proof](../../proof-notes/2026-12-01/open-systems/three-period-sums-do-not-identify-an-ar-4-process-77abd979-5d6.md)

**Independently checked answer**

## Original problem

For all positive integer AR order p and aggregation length q satisfying Assumptions 1–4, the law of the sequence of disjoint q-block sums y_t=Σ_{j=0}^{q−1} x_{tq−j} identifies exactly both the real latent AR(p) coefficient vector φ and its Gaussian innovation variance v>0.

Stable φ roots λ_i reciprocal to zeroes of AR polynomial |λ_i|<1, nonzero terminal coefficient (all λ_i≠0), distinct λ_i^q and iid N(0,v) innovations. Equal observed law means all second-order autocovariances in this centered Gaussian model. Flow sum is fixed. Snapshot observation is Conjecture 1.

[Marko Mlikota, version dated 2026-09-10, Conjecture 2 p.2, eqs. (1),(3), Assumptions 1–4, Proposition 7 and Appendix A.4.](https://arxiv.org/abs/2608.13224v2)

## Result

Three-period sums do not identify an AR(4) process.

The conjecture is false at $p=4,q=3$. The two certified stable real AR(4) models have distinct coefficient vectors and positive, different innovation variances. Each has four different nonzero cubed roots. The corresponding complete stationary Gaussian laws of the sampled flow process coincide.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
