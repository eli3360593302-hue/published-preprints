# A finite absorbing game with a nonlinear discounted payoff trajectory under nearly optimal nonstationary play

**Independently checked answer**

## Original problem

In a finite two-person zero-sum absorbing stochastic game with full action and state monitoring, does Proposition 18 continue to hold for arbitrary, possibly nonstationary and history-dependent ε(λ)-optimal strategy profiles as ε(λ)→0 and λ→0, namely does each normalized discounted prefix, with total weight tending to t, have limiting expected payoff t times the limiting discounted game value?

Finite state and both finite action spaces, only one nonabsorbing state, simultaneous independent player behavioral draws conditional on public past; λ-geometric weights λ(1−λ)^(m−1); unilateral ε(λ)-optimal guarantees against all strategies for both players, not merely mutual expected payoff.

[Sorin–Vigeral, Limit Optimal Trajectories in Zero-Sum Stochastic Games, Dynamic Games and Applications 10 (2020), 555–572. Section 6 Concluding Comments, first open bullet, printed p.571; §3.3 Proposition 18; §2 definitions and normalized λ-discounted prefix](https://doi.org/10.1007/s13235-019-00333-z)

## Result

**Guarantees against arbitrary play.** Prescribe one player and let the other use any strategy. Start at s. Let $A_m$ be the indicator of a live C/R stage m and $J_m$ the indicator of a double R then. The evaluated payoff is

$$
X_\lambda=\sum_{m\ge1}\lambda q^{m-1} A_m-\sum_{m\ge1}q^m J_m .
$$

The factor $q^m$ is the entire discount weight of the stages after m, when a double R will have put play in a₋. On every live stage where the prescribed player continues, their R draw is independent of the opponent's contemporary choice and has probability p. Hence

$$
\mathbb E[J_m]=p\,\mathbb E[A_m\,\mathbf 1_{\{\text{deviator chose }R\}}].
$$

For fixed $\lambda$, $\sum \lambda q^{m-1}=1$ and $\sum q^m p<\infty$, permitting the exchange with expectation in the displayed equations. It follows that $\mathbb E X_\lambda$ is the negative of the expected terminal statistic of the prescribed player, including the last continuing stage if it crosses the threshold or causes absorption. If the play never stops, the terminal statistic exists by absolute convergence. At any first crossing there is no further continuing stage, and a single increment has absolute value at most $p+\lambda$. This gives the pathwise bound $T+p+\lambda$. Thus

$$
|\mathbb E X_\lambda|\ \le\ T+p+\lambda\ \longrightarrow 0
$$

with either player prescribed, uniformly over their respective opponent's deviations. This gives both near-optimality guarantees at s and the guarantees are automatic at the two absorbing states.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
