# Two asymptotically optimal strategies with a nonconstant payoff in a finite stochastic game

**Independently checked answer**

## Original problem

Let Γ=(Ω,I,J,g,q) be a zero-sum stochastic game with finite state space Ω and finite action sets I and J; at stage m, in state ω_m, the players choose i_m∈I and j_m∈J simultaneously, Player 1 receives g_m=g(ω_m,i_m,j_m), and ω_{m+1} is drawn according to q(ω_m,i_m,j_m). Let v_n(ω) be the value of the n-stage average-payoff game and let v*(ω)=lim_{n→∞}v_n(ω). Suppose that (σ_n,ρ_n)_n is any family of strategy pairs for which there exists ε_n→0 such that, for every n≥1 and ω∈Ω, E^ω_{σ_n,ρ}[n^{-1}∑_{m=1}^n g_m]≥v_n(ω)−ε_n for every Player-2 strategy ρ, and E^ω_{σ,ρ_n}[n^{-1}∑_{m=1}^n g_m]≤v_n(ω)+ε_n for every Player-1 strategy σ. Must it follow that, for every ω∈Ω and every t∈(0,1), lim_{n→∞} E^ω_{σ_n,ρ_n}[(tn)^{-1}∑_{m=1}^{⌈tn⌉}g_m]=v*(ω)?

[Section 5](https://arxiv.org/abs/2409.05683)

## Result

Given the past and the deviator's current action, whenever the prescribed player continues at the live state their own R has probability p_m independently of that action. Therefore

$$
\mathbb E[J_m]
   =p_m\,\mathbb E[A_m\mathbf 1_{\{\text{deviator chose }R\}}],
 \qquad
 \mathbb E X_n=-\mathbb E\sum_{m=1}^{M} A_m
              \big(\sqrt{n-m}\,\mathbf 1_{\{\text{deviator chose }R\}}-1\big).
$$

In the last identity we used $(n-m)p_m=\sqrt{n-m}$. The sum on the right is precisely the prescribed player's terminal statistic on that path, including the last continuing stage if it crossed the threshold or produced absorption. If a prefix has strictly exceeded T in absolute value, there is no subsequent stage with A_m=1, because the prescribed player stops at the next live stage. Each increment has absolute value at most $\sqrt n+1$. Hence the absolute value of the final sum is bounded by $T+\sqrt n+1$ on every path. It follows that

$$
|\mathbb E[X_n/n]|\le\varepsilon_n
   :=(n^{7/8}+\sqrt n+1)/n\ \longrightarrow\ 0.
$$

This applies with either player prescribed and covers every history-dependent opponent. Together with exact values in the absorbing states, it proves the required guarantee simultaneously at every initial state. The bound uses conditional expectation and a pathwise threshold, so it does not assume that a deviator's behavior is independent across stages.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
