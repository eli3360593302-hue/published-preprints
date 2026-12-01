# Predictive recursion can miss the conjectured rate at the reciprocal-step endpoint

[Research question card](../../../problems/open-systems/predictive-recursion-can-miss-the-conjectured-rate-at-the-reciprocal-step-endpoint-0fa9428d-a2d.md)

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

## Proof and verification

Original public conjecture: Dixit–Martin [Biometrika 112(2), asae066, §3.3](https://academic.oup.com/biomet/article/112/2/asae066/7914010), [arXiv:2309.13441v4 §3.3](https://arxiv.org/html/2309.13441v4#S3.SS3). Their cited weight range is $\gamma\in(2/3,1]$. The conjectured $n^{1-\gamma/2}K(p^\star,\widehat q_{X^n})\to0$ in probability fails at the included endpoint $\gamma=1$, even for two positive kernels and the true mixture at the midpoint of the whole model interval.

Let the observation space be $\{0,1\}$, counting measure, and the compact mixing-index space be $\{-,+\}$. The kernels are Bernoulli with success probabilities $1/2-h$ and $1/2+h$, respectively, for $h=1/8$, and $p^\star$ is Bernoulli with success probability $1/2$. This is the interior (in the affine line of Bernoulli laws) of the model interval of nonempty interior in the probability simplex on two outcomes. The compactness and kernel-continuity assumptions are immediate and the likelihood-ratio moments are finite because all kernel masses are at least $3/8$. The KL projection is the exact truth, so its log-ratio condition is zero. Start predictive recursion with both weights positive, with plus weight $\theta_0=3/4$, and take $w_i=1/(i+1)$.

Let $\theta_i$ be the plus weight, $e_i=\theta_i-1/2$, and $m_\theta=1/2+2h(\theta-1/2)$ the predictive success probability. Predictive recursion leaves both weights strictly positive because it mixes the current weight and its posterior weight. With $q_\theta$ the corresponding Bernoulli mass function, the exact update increment divided by $w_i$ is
$$
 A(\theta,X_i)=\theta(1-\theta)\frac{p_+(X_i)-p_-(X_i)}{q_\theta(X_i)},\qquad
 \theta=\theta_{i-1}.
$$
For a fair Bernoulli observation,
$$
 \mathbb E[A(\theta,X_i)\mid\theta_{i-1}=\theta]
 =-\frac{4h^2\theta(1-\theta)}{m_\theta(1-m_\theta)}\,(\theta-1/2)
 =-a(\theta)(\theta-1/2).
$$
Since $m_\theta\in[1/2-h,1/2+h]$, $0\le a(\theta)\le h^2/(1/4-h^2)=1/15=:a_*$. The bounded $A$ has bounded martingale-difference remainder $\zeta_i=A(\theta_{i-1},X_i)+a(\theta_{i-1})e_{i-1}$. Thus
$$
 e_i=(1-w_i a(\theta_{i-1}))e_{i-1}+w_i\zeta_i .
$$

Use $P_0=1,\ P_n=\prod_{i=1}^{n}(1-w_i a(\theta_{i-1}))>0$. Each $P_i$ is already measurable before observing $X_i$. Also
$$
 P_n\ge\prod_{i=1}^{n}(1-w_i a_*)\ge c(n+1)^{-a_*}
$$
for a deterministic $c>0$, since the logarithm differs from $-a_*\sum w_i$ by a uniformly bounded term using $\sum w_i^2<\infty$. The rescaled error $M_n=e_n/P_n$ is a square-integrable martingale with increments $w_i\zeta_i/P_i$. Its increment variances sum to a finite number by bounded $\zeta_i$ and $\sum (i+1)^{-2+2a_*}<\infty$. Hence $M_n\to M_\infty$ almost surely and in $L^2$, and $\mathbb E M_\infty=e_0=1/4$. In particular the event $E=\{M_\infty\ne0\}$ has positive probability. On $E$, for all sufficiently large $n$, $|e_n|\ge(c/2)|M_\infty|(n+1)^{-a_*}$.

The Bernoulli divergence is exactly $-\tfrac12\log(1-16h^2e_n^2)$, hence at least $8h^2e_n^2$. On $E$, $n^{1/2}K(p^\star,q_{\theta_n})\to+\infty$ since $1/2-2a_*>0$. For each fixed positive threshold the liminf of the exceedance probability is at least $\mathbb P(E)>0$, by Fatou. This disproves convergence to zero in probability. No boundary true mixing law or failed support of the initial distribution is involved.

## Prior results and range

The slow direction is the small conditional drift of the weakly separated two kernels under the prescribed reciprocal gain. The original conjecture and weight endpoint appear in the published discussion. [Martin–Tokdar 2009](https://doi.org/10.1214/09-EJS458) gives the slower general estimate used in the conjecture and explicitly simulates $\gamma=1$. [Martin 2012, arXiv:1106.4223](https://arxiv.org/abs/1106.4223) studies finite-support PR rates with different step restrictions, with the usual fast power-law prescription below the reciprocal-step endpoint. Classical stochastic approximation has slow small-drift regimes under a fixed reciprocal gain. The above direct calculation verifies that mechanism under the exact original predictive recursion and an interior truth. It uses the endpoint included in the conjecture and supplies no negative conclusion for $2/3<\gamma<1$.
