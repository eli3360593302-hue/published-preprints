# Exact zero terminal states under finite sample-and-hold heat control

[Read the full proof](../../proof-notes/2026-12-01/open-systems/exact-zero-terminal-states-under-finite-sample-and-hold-heat-control-3b4148f6-dfc.md)

**Independently checked answer**

## Original problem

Determine whether the original finite sample-and-hold approximation of the optimal heat tracking problem can retain the prescribed initial datum and exact zero terminal state proposed under Terminal constraints.

Original homogeneous Dirichlet heat flow on bounded C2 domain, piecewise constant L2 spatial controls on uniform finite time grid, fixed spatial mask omega, and exact zero terminal state from arbitrary prescribed initial datum. General finite partitions can strengthen the result.

[Trélat–Wang–Zhang 15M1040670 §1.4 Terminal constraints pp.2794–2795, using original sampled-data control (1.14)–(1.15). arXiv:1509.05932v1 p.7.](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=8)

## Result

For the fixed terminal condition proposed in Trélat–Wang–Zhang §1.4, every finite sample-and-hold mesh with a strictly localized actuator has an empty feasible set for each nonzero initial state on a connected domain. The exact classification extends to moving masks on finite partitions and to disconnected spatial domains. If the actuator is full measure, the original sample-and-hold and impulse optimizations with exact prescribed endpoints converge to the continuous tracking optimum in control, state and cost. The already published localized finite-impulse obstruction is credited as prior.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
