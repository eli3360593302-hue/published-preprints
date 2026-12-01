# A three-mode counterexample to both average dwell-time converses

**Independently checked answer**

## Original problem

Let I={1,…,m} be finite and let f_i:R^n→R^n, i∈I, be locally Lipschitz on R^n\{0}, satisfy f_i(0)=0, and generate unique forward-complete Carathéodory solutions. For each piecewise-constant, right-continuous switching signal σ:R_+→I, consider ẋ=f_{σ(t)}(x), write Φ_σ(t,x) for its solution, and let N_σ(s,t) be the number of discontinuities of σ in [s,t), with t=0 counted as a discontinuity. Fix τ>0 and, for N0∈N, set S_ad(τ,N0)={σ:N_σ(s,t)≤N0+(t-s)/τ for all t≥s≥0}. Is it true that the following two converses hold: (i) if, for every N0∈N, there is a β_N0∈KL such that |Φ_σ(t,x)|≤β_N0(|x|,t) for all σ∈S_ad(τ,N0), x∈R^n, and t≥0, then there exist η_1,η_2∈K_∞ and α≥0 such that |Φ_σ(t,x)|≤η_1(e^{ατN_σ(0,t)}e^{-(1+α)t}η_2(|x|)) for all σ, x, and t≥0; and (ii) for every ρ>0, if, for every N0∈N, there is an M_N0≥0 such that |Φ_σ(t,x)|≤M_N0e^{-ρt}|x| for all σ∈S_ad(τ,N0), x∈R^n, and t≥0, then there exist M>0 and α≥0 such that |Φ_σ(t,x)|≤Me^{ατN_σ(0,t)}e^{-(ρ+α)t}|x| for all admissible σ, x, and t≥0? Here K_∞ denotes the continuous, strictly increasing, unbounded functions R_+→R_+ vanishing at zero, and KL has its standard comparison-function meaning.

f_i locally Lipschitz off 0, f_i(0)=0, unique forward-complete solutions.

[Section 5, Conclusions](https://arxiv.org/abs/2405.03560)

## Result

A single linear switched system with three modes and dimension three, at $\tau=8,\rho=1/100$, satisfies the original ${\rm UGES}_{\rho}$ hypothesis for every finite chatter bound and violates both proposed converse conclusions. The same system satisfies the original qualitative UGAS hypothesis for every bound as well.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
