# full local structural identifiability of the clipped Stommel-box experiment

[Read the full proof](../../proof-notes/2026-12-01/open-systems/full-local-structural-identifiability-of-the-clipped-stommel-box-experiment-662c156e-89b.md)

**Independently checked answer**

## Original problem

For the nonsmooth Stommel-box system on t in [0,1], dot T = theta_1 + 2 sin(20t) - T - T|T-V| and dot V = theta_2 + sin(20t) - V theta_3 - V|T-V|, with T(0)=1, V(0)=2, and measured output y(t)=max(T(t),0.5), is the parameter-to-output map theta=(theta_1,theta_2,theta_3) -> y(.;theta) locally injective at theta*=(3,1.1,0.3)? Equivalently, does there exist a neighborhood N of theta* in R^3 such that, for every theta,theta' in N, y(t;theta)=y(t;theta') for every t in [0,1] implies theta=theta'? This asks whether the authors' observed full-rank 10-by-3 L-SERC matrices for all primary directions d=+-e_i (i=1,2,3), together with their full-rank twin-probing tests using epsilon_twin=0.01, can be upgraded from natural/partial identifiability evidence to local structural identifiability for this fixed experiment.

[Section V](https://arxiv.org/abs/2403.12930)

## Result

**Answer: yes.** The actual temperature output on $[0,1]$ separates every pair of sufficiently nearby parameter triples at the fixed inputs and fixed initial states. This proves the conjecture made after the numerical probing in [Stechlinski–Eisa–Abdelfattah, §V, Eq. (33), arXiv:2403.12930v1](https://arxiv.org/html/2403.12930v1#S5), and [the 2025 published paper, §VI, Eq. (29), pp. 4182–4183](https://doi.org/10.1109/TAC.2025.3533366) ([author-uploaded public full text](https://www.researchgate.net/publication/388379775_Identifiability_and_Observability_of_Nonsmooth_Systems_via_Taylor-Like_Approximations)). The exact threshold printed in the preprint is $0.5$ and in the published paper $1.5$; both are covered. The [authors' code repository](https://github.com/MDCL-UC/L-SERC-Algorithm) numerically implements L-SERC; its ranks are not assumed. Their 2026 nonsmooth averaging and DAE observability continuations concern other questions. Targeted search and their publication lists did not reveal the exact pairwise-injectivity proof.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
