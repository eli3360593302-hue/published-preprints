# Partial-boundary null control can fail without surface diffusion

[Read the full proof](../../proof-notes/2026-12-01/open-systems/partial-boundary-null-control-can-fail-without-surface-diffusion-698bf0dd-f25.md)

**Independently checked answer**

## Original problem

Let T>0, d>0, N≥2, and let Ω⊂R^N be a bounded domain with smooth boundary Γ=∂Ω. For every nonempty relatively open γ⊂⊂Γ and every initial datum (y₀,y₀,Γ)∈L²(Ω)×L²(Γ), consider the dynamic-boundary heat system without surface diffusion: ∂ₜy−dΔy=0 in (0,T)×Ω; ∂ₜy_Γ+d∂_νy=1_γv in (0,T)×Γ; y_Γ=y|_Γ; and (y,y_Γ)|_{t=0}=(y₀,y₀,Γ). Does there exist a boundary control v∈L²((0,T)×γ) such that the corresponding mild solution satisfies y(T)=0 in Ω and y_Γ(T)=0 on Γ? This is known when the boundary equation instead includes the surface-diffusion term −δΔ_Γy_Γ with δ>0.

[Section 4, Open problem 4.1 (The case \delta = 0)](https://arxiv.org/abs/2409.10302v1)

## Result

Partial-boundary null control can fail without surface diffusion.

The localized boundary-control counterpart in Chorfi–Maniar, arXiv:2409.10302v1, Open Problem 4.1 last sentence, refers to Eq. (2.8) and Theorem 2 with the surface diffusion coefficient set to zero. Its arbitrary-positive-time assertion is false. On the unit ball $B\subset\mathbb R^3$ with bulk diffusivity $d>0$, take the nonempty proper cap $\gamma_a=\{\theta\in\partial B:\theta_3>a\}$, $0<a<1$. The system is not null controllable by $L^2$ input restricted to $\gamma_a$ at any time

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
