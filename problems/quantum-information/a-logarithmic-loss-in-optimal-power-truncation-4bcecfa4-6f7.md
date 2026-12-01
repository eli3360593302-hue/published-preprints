# a logarithmic loss in optimal power truncation

**Independently checked answer**

## Original problem

Fix x>0 and c>1, let beta tend to 0 through positive values, and set F(beta)=log((e^{-x beta^c};e^{-beta})_infty), where (z;q)_infty=product_{j=0}^infinity(1-zq^j). Consider the asymptotic expansion F(beta) ~ -pi^2/(6 beta)+(c-1/2)log beta+log x+(log(2pi))/2+x(gamma-log beta)beta^{c-1}-sum_{k=2}^infinity zeta(k)(-x)^k beta^{(c-1)k}/k-sum_{n=1}^infinity sum_{k=0}^{n+1} B_k B_n x^{n+1-k} beta^{k-1+c(n+1-k)}/(k! n (n+1-k)!), with B_k the Bernoulli numbers and gamma Euler's constant. If its partial sums are truncated at largest retained beta-exponent N, can one prove that an optimally chosen truncation order N_* satisfies N_* approximately 4 pi^2/beta and that the corresponding error R_*=|F(beta)-partial sum| is bounded by a constant times sqrt(2 beta)e^{-4 pi^2/beta}/pi^{3/2} as beta tends to 0?

[Section 5, Error analysis](https://arxiv.org/abs/2602.11329v3)

## Result

complete strict counterexample to (43) on its fixed-$x,c$ quantifier, with a matching worst-case scale in the near-$A$ window for this instance. No numerical certificate or claim for the optimal cutoff outside that window is required.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
