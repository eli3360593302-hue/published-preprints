# One desorption is the strict mode in every dimension

**Independently checked answer**

## Original problem

For every d≥1 consider dynamic space packing on Z^d from the empty lattice: deposition attempts at unit rate per site; a deposition occupies its landing site and removes all particles on its 2d nearest neighbours (a deposition on an occupied site replaces that particle). In the steady state let p_n(d) be the probability that one deposition event removes exactly n particles (n=0,…,2d). Prove or disprove the bell-shape inequalities p_1(d)>p_0(d) and p_1(d)>p_2(d)>⋯>p_{2d}(d) for every d≥1. Note (earlier seat): the meaningful version counts per successful deposition (landing site empty, source eq. (27a), sum rules with mean removal 1); counting replacement events as well, the literal statement already fails at d=1.

Per successful deposition (onto an empty site), as in the source; the source computes d=1,2 exactly and d≤11 numerically-exactly per the earlier seat.

[Dandekar–Krapivsky, arXiv v3 §V.B, equations (102a)–(102b), and §V.C](https://arxiv.org/pdf/2306.14358v3#page=11)

## Result

At stationarity for the unit-rate dynamic packing process on $\mathbb Z^d$, condition on an arrival at an empty site. Let $p_k$ be the probability that the arrival removes exactly $k$ occupied nearest neighbours. For every integer $d\ge1$, $p_1>p_0$ and $p_1>p_2>\cdots>p_{2d}$. For $d\ge2$ one also has $p_0>p_2$. Writing $N=2d$, the mode gap obeys $|p_1-p_0-3/(2eN)|\le406e/N^2$. The conditioning excludes replacements at already occupied sites.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
