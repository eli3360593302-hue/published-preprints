# Sharp single-edge control budgets for first-passage moments

[Read the full proof](../../proof-notes/2026-12-01/open-systems/sharp-single-edge-control-budgets-for-first-passage-moments-72ec7e52-1ff.md)

**Independently checked answer**

## Original problem

Determine sharp universal single-directed-rate logarithmic sensitivity bounds and homogeneous sum rules for higher first-passage moments, splitting probabilities, and target-conditioned moments on the same finite absorbing Markov networks.

Finite continuous-time Markov chain with finitely many transient states and fixed absorbing channels; absorption is almost sure from every retained state. Perturb one positive directed edge rate, other rates fixed. Condition only on outcomes of positive probability and measure actual physical first-passage time.

[Liang–Bao arXiv:2608.06368v2 §VI paragraph beginning with homogeneity, explicitly asks if the local bound travels to higher completion moments, splitting probabilities and conditional completion times. Original equations (1)–(3) set finite-chain single-directed-edge log response.](https://arxiv.org/html/2608.06368v2#S6)

## Result

For every finite continuous-time Markov chain with an almost surely reached absorbing set, every positive individual directed rate, and every positive integer $n$, the absolute log-sensitivity of the $n$-th raw absorption-time moment is at most $n$, and of the moment conditional on any positive-probability absorbing class is at most $n+1$. The splitting probability and its odds (when defined) have unit bounds. All (two-sided) constants are sharp over finite networks. The result includes the order-$n$ time scales obtained by taking $n$-th roots, and identifies the failure of the mean's unit constant for *conditional* mean time. Precision observables depending on the central variance, full distributions and semi-Markov dynamics are distinct questions.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
