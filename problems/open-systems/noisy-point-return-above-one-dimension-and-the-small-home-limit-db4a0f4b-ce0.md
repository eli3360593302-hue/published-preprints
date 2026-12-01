# Noisy point return above one dimension and the small-home limit

[Read the full proof](../../proof-notes/2026-12-01/open-systems/noisy-point-return-above-one-dimension-and-the-small-home-limit-db4a0f4b-ce0.md)

**Independently checked answer**

## Original problem

Analyze the literal higher-dimensional version of the bounded, competing-absorber search with stochastic trapping return stopped at exact home, and decide whether it has a finite-mean, finite-work analog. Quantify the genuine small capture-radius approximation when the literal point is impossible.

Any bounded exploration domain Ω in R^n (n≥2) with usual Brownian first-exit detection, a fixed interior home, positive exploration resetting rate, and active return diffusion on all of R^n independent of exploration with absorption disabled. Point-return trap is radial and monotone attractive as in the original radial extension. Keep switch work with both on/off phases and do not substitute deterministic return.

[Chen–Tang–Li arXiv:2611.23790v1 §VII final paragraph explicitly proposes higher-dimensional search geometries; §II lines 59–77 specify full-space noisy return stopped at point home, §V Eqs. (37)–(39) specify switch work.](https://arxiv.org/html/2611.23790v1#S7)

## Result

**Result.** With a finite trap minimum, the noisy return never reaches an exact point. The global search completes with precisely its first-cycle target probability and has infinite mean. Allowing an attractive singular trap that makes the point accessible cannot give a finite switching-work implementation, because the switch-off at the point has infinite work. For a continuous finite trap at the origin with finite radial speed mass, capture at radius $\epsilon>0$ and a separate center correction repairs finiteness and gives a sharp divergence in the limit. The mean search time grows as the mean number of full restarts times
$
 \frac{Z_V}{d}
 \begin{cases}
 \log(1/\epsilon),&n=2,\\
 \epsilon^{2-n}/(n-2),&n\ge3,
 \end{cases}
 \qquad Z_V=\int_0^\infty y^{n-1}e^{-V(y)/d}\,dy,
 \tag{1}
$
where $V(0)=0$ for this normalization. The mean trap switching work has a finite limit. For the family of positive linear radial traps, the divergence also holds when the strengths are tuned to hold the mean trap switching work exactly at any prescribed positive value.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
