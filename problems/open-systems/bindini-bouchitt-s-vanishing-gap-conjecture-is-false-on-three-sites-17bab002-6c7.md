# Bindini–Bouchitté's vanishing gap conjecture is false on three sites

[Read the full proof](../../proof-notes/2026-12-01/open-systems/bindini-bouchitt-s-vanishing-gap-conjecture-is-false-on-three-sites-17bab002-6c7.md)

**Independently checked answer**

## Original problem

Fix an integer d≥1 and a lower semicontinuous function ℓ:[0,∞)→[0,∞] with ℓ(0)>0 and ℓ(r)→0 as r→∞. For every integer k≥2 and probability measure μ on R^d, let C_k(μ) be the infimum of ∫[2/(k(k−1)) Σ_{1≤p<q≤k} ℓ(|x_p−x_q|)] dP over probability measures P on (R^d)^k whose k marginals all equal μ. Fix any probability measure ρ on R^d and θ∈(0,1]. For each integer N≥2, minimize Σ_{k=2}^N [k(k−1)/(N(N−1))]a_k C_k(ρ_k) over a_k≥0 and probability measures ρ_k on R^d satisfying Σ_{k=1}^N a_k≤1 and Σ_{k=1}^N(k/N)a_kρ_k=θρ. Among the minimizers, choose one minimizing the difference between the largest and smallest indices k with a_k>0, and call those indices K_+(N) and K_−(N). Do K_−(N)/N and K_+(N)/N both converge to θ as N→∞?

[Section 2.2, The vanishing gap conjecture](https://arxiv.org/abs/2210.06532v1)

## Result

, Bindini–Bouchitté, [arXiv:2210.06532v1 §2.2, Conjecture 2.1, equation (2.4)](https://arxiv.org/html/2210.06532v1#S2.SS2), journal DOI [10.1515/ACV-2022-0085](https://doi.org/10.1515/ACV-2022-0085). In dimension one there is an admissible probability $\rho$ and $\theta=1/2$ for which **every** optimal stratification satisfies

$$
\limsup_{N\to\infty}K_-(N,\theta\rho)/N\le 35/72<1/2.
$$

This includes their optimum with least support gap and refutes even the weaker $\limsup$ assertion printed in (2.4). The very same certificate disproves the quadratic-scaling consequence of §3, $C_\infty(\rho/2)\le35/192<3/16=\tfrac14C_\infty(\rho)$. This is recorded once under #21783; #23499 is its overlapping same-witness implication. It does not address the independently restricted finite-$N$, positive-semidefinite-kernel equality in #21782.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
