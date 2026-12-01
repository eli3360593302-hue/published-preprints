# Exact rotation-twisted capacity of the real bidisc

**Independently checked answer**

## Original problem

For every integer n ≥ 1, every A ∈ O(n), and every origin-symmetric convex body Δ ⊂ R^n, set Δ° = {p ∈ R^n : ⟨p,q⟩ ≤ 1 for all q ∈ Δ} and Ψ_A(q,p) = (Aq,Ap) on R^n_q × R^n_p. Equip this space with ω₀ = Σᵢ dqᵢ ∧ dpᵢ and J(q,p) = (−p,q), and set t(Ψ_A) = min{s ∈ (0,2π] : det(Ψ_A − e^{sJ}) = 0}. For a convex body D containing 0, let c_EHZ^{Ψ_A}(D) be the least positive action (1/2)∫₀ᵀ⟨−Jẋ(t),x(t)⟩dt of a nonconstant absolutely continuous curve x:[0,T]→∂D satisfying x(T)=Ψ_Ax(0) and ẋ(t)∈J N_D(x(t)) almost everywhere, where N_D(z)={v:⟨y−z,v⟩≤0 for all y∈D}. The case A=I_n gives the known identity c_HZ(Δ×Δ°)=4, with t(Ψ_{I_n})=2π. Does c_EHZ^{Ψ_A}(Δ×Δ°)=(2/π)t(Ψ_A) hold for every such A and Δ?

[Section 1.2, Remark 1.13(iii)](https://arxiv.org/abs/2302.12102v1)

## Result

For $0<\theta\le\pi$, under $q+ip\in\mathbb C^2$, $e^{sJ}$ acts by $e^{is}I$ and $\Psi$ by the complex-linear matrix $A_\theta$ with eigenvalues $e^{\pm i\theta}$. Thus the least allowed positive $s$ is $\mathfrak t(\Psi)=\theta$, in agreement with the source Eq. (1.26). At $\theta=\pi/2$ its equation (1.36) predicts $1$, while the actual capacity is $\sqrt2$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
