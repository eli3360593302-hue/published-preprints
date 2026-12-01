# Predictive recursion can miss the conjectured rate at the reciprocal-step endpoint

[Read the full proof](../../proof-notes/2026-12-01/open-systems/predictive-recursion-can-miss-the-conjectured-rate-at-the-reciprocal-step-endpoint-0fa9428d-a2d.md)

**Independently checked answer**

## Original problem

Let X_1,X_2,... be iid from P^star with density p^star. Fix a compact mixing-index space U and kernel densities {p_u:u in U} such that u -> p_u(x) is continuous for almost every x, and let C=co({P_u:u in U}) be their mixture class. Starting from a mixing distribution qhatPsi_0 on U, define predictive recursion by qhatPsi_i(du)=(1-w_i)qhatPsi_{i-1}(du)+w_i p_u(X_i)qhatPsi_{i-1}(du)/[integral_U p_v(X_i)qhatPsi_{i-1}(dv)], with w_i=(i+1)^(-gamma) for every i>=1 and gamma in (2/3,1], and set qhat_{X^n}(x)=integral_U p_u(x)qhatPsi_n(du). Assume P^star lies in the interior of C, sup_{u_1,u_2 in U} integral {p_{u_1}(x)/p_{u_2}(x)}^2p^star(x)dx<infinity, and, for the KL projection Q^star in C with density q^star, integral {log[p^star(x)/q^star(x)]}^2p^star(x)dx<infinity. Writing K(p,q)=integral log[p(x)/q(x)]p(x)dx, the known conservative result is n^(1-gamma)K(p^star,qhat_{X^n})->0 in P^star-probability. Is it true, under these same assumptions, that n^(1-gamma/2)K(p^star,qhat_{X^n})->0 in P^star-probability as n->infinity?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 3.3 Asymptotic growth rate; quote: "In fact, our empirical work suggest the following conjecture: n^{1−γ/2}K(p⋆, q̂_{Xn}) → 0; see Section 6. If true, then this would be near-optimal in certain cases."](https://arxiv.org/abs/2309.13441)

## Result

Use $P_0=1,\ P_n=\prod_{i=1}^{n}(1-w_i a(\theta_{i-1}))>0$. Each $P_i$ is already measurable before observing $X_i$. Also

$$
P_n\ge\prod_{i=1}^{n}(1-w_i a_*)\ge c(n+1)^{-a_*}
$$

for a deterministic $c>0$, since the logarithm differs from $-a_*\sum w_i$ by a uniformly bounded term using $\sum w_i^2<\infty$. The rescaled error $M_n=e_n/P_n$ is a square-integrable martingale with increments $w_i\zeta_i/P_i$. Its increment variances sum to a finite number by bounded $\zeta_i$ and $\sum (i+1)^{-2+2a_*}<\infty$. Hence $M_n\to M_\infty$ almost surely and in $L^2$, and $\mathbb E M_\infty=e_0=1/4$. In particular the event $E=\{M_\infty\ne0\}$ has positive probability. On $E$, for all sufficiently large $n$, $|e_n|\ge(c/2)|M_\infty|(n+1)^{-a_*}$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
