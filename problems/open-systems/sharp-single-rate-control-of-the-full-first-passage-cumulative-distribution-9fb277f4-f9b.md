# Sharp single-rate control of the full first-passage cumulative distribution

**Independently checked answer**

## Original problem

Determine whether finite deadline probabilities across the full first-passage CDF have a sharp universal single-edge rate bound, including outcome-marked/conditioned distributions, and whether this extends pointwise to survival or first-passage densities.

Finite continuous-time absorbing Markov chain with almost sure absorption from every retained state, fixed start, one positive directed physical rate varied while all other rates are fixed. Preserve the same deadline and absorbing labels, and condition only on positive-probability outcomes.

[Liang–Bao arXiv:2608.06368v2 §VI final sentence explicitly asks for a response bound on full first-passage distributions; original Eqs. (1)–(3) define individual directed-rate perturbation.](https://arxiv.org/html/2608.06368v2#S6)

## Result

For any finite absorbing continuous-time Markov chain, fixed initial state, and one positive physical directed rate $k$, put $F_B(t;k)=\Pr_k(T\le t,\ J\in B)$, where $B$ is any class of terminal absorption labels. For every $t\ge0$, rate ratio $c\ge1$, and such class,
$$
c^{-1}F_B(t;k)\ \le\ F_B(t;ck)\ \le\ c F_B(t;k).
\tag{1}
$$
This includes the ordinary CDF. If the class has positive probability, the corresponding conditional CDF satisfies the same inequalities with $c^{\pm2}$ in place of $c^{\pm1}$. All four exponents are optimal. In contrast, the survival probability and first-passage density each have unbounded pointwise log-sensitivity of either sign, already in chains with at most two transient states. General semi-Markov changes to the controlled holding-time law are a separate case.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
