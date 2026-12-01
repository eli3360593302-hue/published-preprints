# Entropy-optimal beta priors give asymptotically minimax Bernoulli estimators

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/entropy-optimal-beta-priors-give-asymptotically-minimax-bernoulli-estimators-18664838-24a.md)

**Independently checked answer**

## Original problem

For each integer n >= 1, let X_1,...,X_n be independent Bernoulli(theta) variables with theta in (0,1), let S_n=sum_{i=1}^n X_i, and, within the Beta(alpha,beta) conjugate family with alpha,beta>0 under logarithmic scoring, let Beta(alpha_n,alpha_n) be a symmetric Bayesimax prior maximizing the prior-predictive expected posterior differential Shannon entropy H(Theta|X^(n)). Its posterior-mean estimator is delta_n(S_n)=(S_n+alpha_n)/(n+2alpha_n); the numerical Bayesimax solutions satisfy alpha_n approximately sqrt(n/4), the value for which the Beta(sqrt(n/4),sqrt(n/4)) posterior mean has constant MSE in theta. Does delta_n asymptotically attain the squared-error minimax risk, i.e., does [sup_{theta in (0,1)} E_theta{(delta_n(S_n)-theta)^2}]/R_n^* tend to 1 as n tends to infinity, where R_n^*=inf_T sup_{theta in (0,1)} E_theta{(T(X^(n))-theta)^2} and the infimum is over all estimators T based on X^(n)?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 6.2, Beta-Bernoulli; quote: "suggesting that the Bayesimax point estimator approximates asymptotic minimaxity with respect to squared-error loss."](https://arxiv.org/abs/2508.15976)

## Result

For every $n\ge1$ an expected posterior Shannon-entropy maximizer exists in the positive Beta family and in its symmetric subfamily. For any sequence of maximizing $(\alpha_n,\beta_n)$ in either class,

$$
\alpha_n/\sqrt n\longrightarrow1/2,\qquad
 \beta_n/\sqrt n\longrightarrow1/2.
$$

The posterior mean based on any such sequence has worst-case squared-error risk divided by the exact minimax risk tending to $1$. The unrestricted asymptotic assertion allows the optimizers to be asymmetric at finite $n$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
