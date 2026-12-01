# A strongly convex drift whose Brownian GCM slope is not unimodal at zero

[Read the full proof](../../proof-notes/2026-12-01/quantum-information/a-strongly-convex-drift-whose-brownian-gcm-slope-is-not-unimodal-at-zero-e7e0a04b-7a0.md)

**Independently checked answer**

## Original problem

Let B be standard two-sided Brownian motion on R with B(0)=0. For every deterministic function d:R→[0,∞) with d(0)=0 that is μ-strongly convex for some μ>0, let Z_d be the left slope at 0 of the greatest convex minorant of t↦B(t)+d(t) on R. Symmetry about zero is known when d is even. Is the distribution of Z_d unimodal with mode 0 for every such d, including those that are not even (that is, is its distribution function convex on (-∞,0) and concave on (0,∞))?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 5, Discussion; quote: "Another interesting direction would be to understand the unimodality of the slGCM distribution. From the plots of the limiting distribution in our examples, we conjecture that unimodality at zero holds true for the slGCM for any non-negative strongly convex drift function which is zero at zero. This would allow us to use unimodal HulC from Kuchibhotla et al. (2021) for asymptotically valid inference."](https://arxiv.org/abs/2310.20058)

## Result

**Answer.** No. A counterexample is $d(t)=t^2+2(t)_+$. It has $d(0)=0$, $d\ge0$, and $d(t)-t^2$ is convex, so its strong convexity parameter can be taken to be 2. A sequence of smooth strongly convex approximations also eventually violates the claimed unimodality.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
