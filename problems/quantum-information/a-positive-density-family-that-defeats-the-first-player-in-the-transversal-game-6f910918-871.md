# A positive-density family that defeats the first player in the transversal game

**Independently checked answer**

## Original problem

Let g(n) be the least m such that for every family F of at least m transversals of the n×n square, the first player can force a win in the shared-F Maker–Maker game. The conjecture is g(n)/n!→0.

Every allowed winning transversal for both players belongs to arbitrary F. A transversal is a perfect matching of the grid rows and columns. X's winning strategy may depend on F; the threshold is adversarial over the whole family.

[Žarko Ranđelović arXiv:2401.16768v4 Conj.7, published 2026-11-25 DOI 10.46298/dmtcs.19063](https://arxiv.org/abs/2401.16768)

## Result

Every $n\ge4$ admits a fixed shared winning family of density at least $1/3$ for which the first player cannot force a win. The density of the explicit families tends to $1-e^{-1/2}$. Consequently $\liminf_{n\to\infty}g(n)/n!\ge 1-e^{-1/2}$, refuting the author's Conjecture 7.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
