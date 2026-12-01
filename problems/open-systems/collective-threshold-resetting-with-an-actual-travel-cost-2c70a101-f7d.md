# Collective threshold resetting with an actual travel cost

**Mathematics checked, prior coverage under review**

## Original problem

For collective Brownian threshold resetting, incorporate the actual distance travelled by every returned particle in the search-time objective and determine whether an optimal finite threshold exists, including how the threshold behaves under large distance price.

Original N independent 1D Brownian searchers, fixed common start a>0, target 0, global instantaneous reset to a when any first reaches L>a. Charge the actual sum of |X_i-a| at each shared reset, including non-triggering particles. Minimize mean first passage plus a nonnegative weight times accumulated distance.

[Biswas–Majumdar–Pal J. Phys. A 59 385002 (2026), arXiv:2603.25338v3 §IV final two sentences, Eq. (50) and Fig. 7. Replace constant per-reset charge by reset travel distance while retaining the same shared threshold model.](https://arxiv.org/html/2603.25338v3#S4)

## Result

For every finite integer $N\ge1$, common starting position $a>0$, diffusion coefficient $D>0$ and time per distance price $\gamma\ge0$, the exact distance-marked law below holds in the original shared threshold model. For $N=1$, total mean travel is $a$, so the best mean-time-plus-distance value is an endpoint infimum. For every $N\ge2$, a finite threshold $L>a$ minimizes the objective at every finite price. All global minimizing thresholds have a sharp asymptotically linear law in $D\gamma$ as $\gamma\to\infty$, with a different logarithmic time regime for $N=2$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
