# New support destroys TV-geodesic convexity of the ergodic best-response functional

**Independently checked answer**

## Original problem

Let 𝕋=[0,1] with periodic boundary conditions, let ℙ(𝕋) be the probability measures on 𝕋, and let |μ|TV=∫𝕋|μ|(dx) for signed measures μ. Assume P,f ∈ L∞(𝕋), P,f ≥ 0, and neither P nor f is identically zero. For each m ∈ ℙ(𝕋), let θ[m] be the solution of −Δθ+Pθ=f−m on 𝕋, and define the Best Response functional F(m)=||θ[m]||L∞(𝕋)−inf{x ∈ supp(m)}θm. Although m ↦ ||θ[m]||L∞(𝕋) is geodesically convex, is F geodesically convex in (ℙ(𝕋),TV), namely: for every m0,m1 ∈ ℙ(𝕋), does there exist a curve m:[0,1]→ℙ(𝕋) with m(0)=m0, m(1)=m1, |m(s)−m(t)|TV=|s−t||m0−m1|TV for all s,t ∈ [0,1], and F(m(t))≤(1−t)F(m0)+tF(m1) for every t ∈ [0,1]?

[Section 3](https://arxiv.org/abs/2411.07331)

## Result

**Coverage checked.** The source proves convexity of the different maximum functional in Proposition 3.11 and identifies the support dependence in Remark 3.12, without the two-atom or all-geodesics argument. Targeted successor preprint, author-list and GitHub/Lean searches returned related flow methods but no prior strict counterexample to the original weak convexity question.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
