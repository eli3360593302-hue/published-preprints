# The fixed-sample Pearson VII location MLE is integrable at m=0.6, n=10

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/the-fixed-sample-pearson-vii-location-mle-is-integrable-at-m-0-6-n-10-e0c633fb-44b.md)

**Independently checked answer**

## Original problem

Let \theta\in\mathbb R and let X_1,\ldots,X_{10} be i.i.d. with density x\mapsto c_{0.6}(1+(x-\theta)^2)^{-0.6} on \mathbb R, where c_{0.6}=(\int_{\mathbb R}(1+x^2)^{-0.6}\,dx)^{-1}; the scale is known and equal to 1. Let \hat{\theta}_{10} be a measurable maximizer, over t\in\mathbb R, of \prod_{i=1}^{10}(1+(X_i-t)^2)^{-0.6}. Although the paper's integrability theorem gives a polynomial upper-tail bound only for all sufficiently large n, do there exist constants C>0 and r_0>0 such that, for every r\ge r_0, P(\hat{\theta}_{10}-\theta>r)\ge C r^{-1}? In particular, can one rigorously prove that \hat{\theta}_{10} is not integrable?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 8.1, Bias; quote: "This table suggests that θ̂_n is not integrable for m = 0.6 and n = 10. In this case, it is interesting to compute P(θ̂_n - θ > r) for large r. We approximate this probability by the proportion of simulated values which are larger than r among the N = 10^7 simulated observations. ... This table suggests that there exists C > 0 such that P(θ̂_n - θ > r) ≥ Cr^{-1} for large r, which implies θ̂_n is not integrable."](https://arxiv.org/abs/2511.03535)

## Result

For all real location parameters θ and every measurable choice of a global likelihood maximizer for the known unit-scale Pearson VII model with m=0.6 and n=10, the absolute error has a finite p-th moment exactly for 0<p<9/5. Its positive tail has logarithmic power exponent −9/5. In particular it is integrable, and its right tail is o(r⁻¹).

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
