# the proposed Hawk–Dove threshold $3/5$ is not necessary

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/the-proposed-hawk-dove-threshold-3-5-is-not-necessary-e136a4e9-dcb.md)

**Independently checked answer**

## Original problem

For every pair of integers N,M>=3, consider the stochastic evolutionary game on the N x M toroidal grid in which each node has strategy C or D and plays the symmetric hawk-dove game with payoff matrix [[b/2,0],[b,(b-1)/2]], where 0<b<1. At each discrete time, every node independently chooses one of its four neighbors uniformly; it keeps its strategy if its payoff is at least that neighbor's payoff, and otherwise adopts the neighbor's strategy with conditional probability at least delta>0. Theorem 3.2 proves that, for every initial strategy configuration, the resulting process reaches a fixed configuration in finite time almost surely when b>3/5. Is b>3/5 also necessary: namely, does this finite-time almost-sure convergence from every initial configuration hold if and only if b>3/5 (equivalently, does it fail for every 0<b<=3/5)?

Sufficiency b>3/5 proved.

[Section V](https://arxiv.org/abs/2306.16628)

## Result

Work in the source's deterministic comparison control from §3-A: select one neighboring vertex at every site and force imitation exactly when the selected payoff is strictly higher. Both homogeneous configurations are fixed. We show that one of the two is reachable from every configuration, with a deterministic length bound. At all stages an existing $D$ can be kept $D$: it can select another $D$ if one exists, and otherwise its payoff is maximal against its neighbors. An existing $C$ can be kept if it has a $C$ neighbor or a nonisolated $D$ neighbor.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
