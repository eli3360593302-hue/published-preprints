# Exact terminal rest with simultaneous approximate boundary heat flux tracking

[Read the full proof](../../proof-notes/2026-12-01/open-systems/exact-terminal-rest-with-simultaneous-approximate-boundary-heat-flux-tracking-9b040c08-3ae.md)

**Independently checked answer**

## Original problem

Can the same Dirichlet boundary control drive the actual heat state exactly to rest at T and approximate an arbitrary prescribed L2 trajectory of the outward normal flux on the separate observed boundary patch over the full prescribed tracking interval?

Every bounded smooth connected domain, both nonempty relatively open control and observation patches disjoint; every T>0. Natural L2 time-boundary control and flux target, zero initial state for the main result and any initial state with L2 free observed flux; arbitrary L2 initial state on a positive-start observation window. Exact terminal state in the Dirichlet transposition trace, no post-T cleanup.

[Bárcena-Petisco–Zuazua 10.1109/TAC.2024.3476174 §V Simultaneous tracking and null control; arXiv:2310.00314v3 p.6 lines 904–907; model (1),(2),(16) and approximate convention in Proposition II.1](https://arxiv.org/pdf/2310.00314v3#page=6)

## Result

Every bounded connected $C^1$ Euclidean domain and finite $T>0$, with the original Dirichlet actuator on any nonempty relatively open control patch and flux target on a separated observation patch. One control in $L^2$ on that patch and over $(0,T)$ imposes the terminal state exactly and approximates every $L^2$ flux target. The theorem allows arbitrary initial $L^2$ data when the observation starts at positive time, and allows time zero whenever the initial state's free observed flux is in $L^2$, including the source's zero initial state.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
