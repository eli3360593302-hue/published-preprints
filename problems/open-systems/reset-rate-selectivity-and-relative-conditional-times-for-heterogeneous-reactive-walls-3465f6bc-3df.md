# Reset-rate selectivity and relative conditional times for heterogeneous reactive walls

**Independently checked answer**

## Original problem

Determine the complete global influence of the Poisson reset rate on the selected target probability in the two competing heterogeneous Robin endpoint model, in particular whether increasing the reset rate must favor the nearer target, and when an interior switch occurs.

One Brownian searcher with diffusion coefficient D and common fixed reset/start point a in (0,L). Two finite strictly positive, potentially unequal Robin surface reactivities, with independent exponential clock and all other features of source. Target outcome denotes absorption, not merely boundary encounter.

[Ghosh–Pal–Ghosh–Pal arXiv:2609.02355 §V line 240 heterogeneous target reactivities; exact original outgoing reactive fluxes (6)–(7) and Poisson regeneration §III–IV. Related contrast Newton–Vega Coso arXiv:2611.01756 §9 no interior optimum for absorbing constant drift and §10.3(3) discrete counterpart.](https://arxiv.org/html/2609.02355#S5)

## Result

**Result.** When $a<b$, the left-target success probability as a function of the Poisson reset rate $r$ is either strictly increasing for all positive $r$, or it has exactly one nondegenerate interior minimum. The latter occurs exactly when
$
  \frac{b^2}{a^2}\,
  \frac{(3+B)(1+A)}{(3+A)(1+B)}<1,
  \qquad A=k_0a/D,\quad B=k_Lb/D.
 \tag{1}
$
At equality the initial derivative vanishes and the probability is strictly increasing at positive rates. If a minimum occurs, increasing the reset rate initially *disfavors* the nearer wall, then ultimately drives its probability to one. The conditional mean given reaction at the nearer wall is strictly larger than the one given the farther wall exactly on the initial decreasing part. At the unique turning rate the two conditional means are equal, and afterward the nearer wall reacts sooner in conditional mean. For $a>b$, reflect left and right, so the probability of the farther left wall instead has at most one interior maximum. At equal distances, the higher-reactivity wall's probability grows strictly whenever the reactivities differ; equal reactivities give probability $1/2$ and equal conditional means for all rates.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
