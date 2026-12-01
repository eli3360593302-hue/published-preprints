# A narrow observation cusp disproves the proposed critical-time cost

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-narrow-observation-cusp-disproves-the-proposed-critical-time-cost-b3f2458b-dfb.md)

**Independently checked answer**

## Original problem

Let d≥2, ṡd≥1, R>0, let B_R⊂R^d be the open ball centered at 0 of radius R, and let ṡΩ⊂R^ṡd be a smooth bounded open set. For each nonempty open set ω⊂B_R, set Ω=B_R×ṡΩ and T*=inf_{x∈ω}||x||²/(2d). Consider every solution y∈C⁰([0,T];L²(Ω)) with initial datum y(0)=y₀∈L²(Ω) of ∂_t y−Δ_x y−||x||²Δ_ṡx y=0 in (0,T)×B_R×ṡΩ, with y=0 on (0,T)×∂B_R×ṡΩ. Is it true that there exists c>0 such that, for every T>T* and every such solution y, ∫_{B_R×ṡΩ}|y(T)|² ≤ exp(c/(T−T*))∫_0^T∫_{ω×ṡΩ}|y|²? This would sharpen the proved complete-annulus estimate exp(c_β/(T−T*)^β) for every β>1, for which β=1 is not available because c_β→∞ as β→1.

[Section 4.2, Blow-up in the observability cost as T -> T^*](https://arxiv.org/abs/2604.01419v1)

## Result

A narrow observation cusp disproves the proposed critical-time cost.

For any $d\ge2$, $R>0$, smooth bounded transverse domain $\widetilde\Omega$, inner radius $0<r<R$, and $p>1$, there is a fixed connected open set $\omega\subset B_R$ with $\inf_{\omega}|x|=r$ and a sequence $T_j\downarrow T^*=r^2/(2d)$ on which the squared observability cost is at least $\exp[c_p(T_j-T^*)^{-p}]$, for some $c_p>0$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
