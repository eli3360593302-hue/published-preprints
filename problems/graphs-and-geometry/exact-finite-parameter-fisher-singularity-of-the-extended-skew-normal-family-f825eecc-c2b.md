# Exact finite-parameter Fisher singularity of the extended skew-normal family

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/exact-finite-parameter-fisher-singularity-of-the-extended-skew-normal-family-f825eecc-c2b.md)

**Independently checked answer**

## Original problem

Let Y have the bivariate extended skew-normal density f(y;θ)=φ₂(y−ξ;Ω)Φ(τ√(1+αᵀRα)+αᵀD⁻¹(y−ξ))/Φ(τ), y∈ℝ², where φ₂(·;Ω) is the centered bivariate normal density with covariance Ω, Φ is the standard normal distribution function, ξ∈ℝ², Ω is any positive-definite 2-by-2 matrix, D=diag(√Ω₁₁,√Ω₂₂), R=D⁻¹ΩD⁻¹, α=(α₁,α₂)ᵀ∈ℝ², and τ∈ℝ. For the full direct parameter vector θ=(ξ₁,ξ₂,Ω₁₁,Ω₁₂,Ω₂₂,α₁,α₂,τ), let I(θ) be the expected Fisher information matrix for one observation. Numerical exploration suggests singularity at α=(0,0) and also shows determinants approaching zero when some parameters diverge. Is I(θ) singular at finite parameter values if and only if α=(0,0)?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 3.5.2, Numerical exploration; quote: "It appears that the matrix is singular only when $\alpha=(0,0)$, but not with other values of the asymmetry parameter."](https://arxiv.org/abs/2309.10502)

## Result

For every finite direct parameter in the bivariate extended skew-normal family, with arbitrary positive definite $\Omega$, expected Fisher information is singular exactly at $\alpha=0$. In fact the same argument applies to arbitrary finite dimension $d$, where the rank on $\alpha=0$ is $d+d(d+1)/2$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
