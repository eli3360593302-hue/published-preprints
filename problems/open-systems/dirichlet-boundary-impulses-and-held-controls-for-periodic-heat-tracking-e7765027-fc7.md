# Dirichlet boundary impulses and held controls for periodic heat tracking

[Read the full proof](../../proof-notes/2026-12-01/open-systems/dirichlet-boundary-impulses-and-held-controls-for-periodic-heat-tracking-e7765027-fc7.md)

**Independently checked answer**

## Original problem

Determine what becomes of the original periodic heat tracking and its impulse and sample-and-hold approximations when one acts through an actual unbounded Dirichlet boundary port.

Bounded smooth domain as in source, periodic terminal condition, arbitrary reference in L2 time and volume, quadratic state and boundary control norms. With impulses retain true boundary Dirac commands and the original L2 volume tracking integral; with sample-and-hold retain exact physical continuous evolution and constant boundary values per original time cell.

[Trélat–Wang–Zhang 15M1040670 §1.4 More general control operators p.2795, explicit Dirichlet boundary case. arXiv:1509.05932v1 p.8.](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=9)

## Result

For Trélat–Wang–Zhang's periodic quadratic heat tracking problem with a genuine Dirichlet boundary actuator in $L^2$, every nonzero boundary impulse gives infinite volume tracking cost. On bounded $C^2$ domains the original piecewise-constant time constraints, with exact continuous PDE evolution, give $O(h^{1/4})$ optimal control error and $O(h^{1/2})$ volume state and optimal value errors. These uniform orders are sharp on an interval. Actual energy trajectories converge uniformly in time for each fixed reference, although there is no uniform $L^2$-reference-to-$C_tL^2_x$ convergence rate. The two discretizations address the same original Dirichlet boundary question,

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
