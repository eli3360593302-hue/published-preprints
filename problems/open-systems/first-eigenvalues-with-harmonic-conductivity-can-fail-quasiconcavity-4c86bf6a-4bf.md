# First eigenvalues with harmonic conductivity can fail quasiconcavity

[Read the full proof](../../proof-notes/2026-12-01/open-systems/first-eigenvalues-with-harmonic-conductivity-can-fail-quasiconcavity-4c86bf6a-4bf.md)

**Independently checked answer**

## Original problem

Let Ω ⊂ R^N be a regular bounded open set, let 0 < γ < |Ω|, and set ad*_γ = {θ ∈ L∞(Ω) : 0 ≤ θ ≤ 1 a.e. in Ω and ∫_Ω θ dx = γ}. For 0 < c₁ < c₂ define c⁻(θ) = ((1−θ)/c₁ + θ/c₂)⁻¹. First, for 0 < ρ₁ < ρ₂ and ρ(θ) = ρ₁ + (ρ₂−ρ₁)θ, consider λ_both(θ) = inf_{u ∈ H_0^1(Ω)\{0}} [∫_Ω c⁻(θ)|∇u|² dx]/[∫_Ω ρ(θ)u² dx]. Second, with density constant ρ₁ = ρ₂ = 1, consider λ_num(θ) = inf_{u ∈ H_0^1(Ω)\{0}} [∫_Ω c⁻(θ)|∇u|² dx]/[∫_Ω u² dx]. Is each of λ_both and λ_num genuinely non-pseudo-concave on ad*_γ in the paper's sense—namely, does neither admit a locally Lipschitz pseudo-concave extension to any open convex neighborhood of ad*_γ in L∞(Ω), where pseudo-concavity means that f(θ) < f(θ′) implies ⟨g,θ′−θ⟩ > 0 for every Clarke subgradient g ∈ ∂f(θ)?

[Section 3.2, Table 1](https://arxiv.org/abs/2503.02391v3)

## Result

Thus the midpoint defect is strict whenever $b<5a$. For an explicit instance with density and conductivity both varying, take $c_1=\rho_1=1$, $c_2=\rho_2=2$, and $\theta_*=1/2$. Then $a=b=2/3$, and the coefficient in (1) is $8/27$. This supplies a counterexample with both contrasts strictly positive. In the constant-density case (1) gives the positive coefficient $5a^2/12$ for every strictly positive conductivity contrast.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
