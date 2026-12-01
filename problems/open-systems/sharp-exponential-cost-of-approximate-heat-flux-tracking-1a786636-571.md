# Sharp exponential cost of approximate heat flux tracking

[Read the full proof](../../proof-notes/2026-12-01/open-systems/sharp-exponential-cost-of-approximate-heat-flux-tracking-1a786636-571.md)

**Independently checked answer**

## Original problem

Determine if the same uniform-in-time approximate boundary heat flux tracking cost can improve from exp(C epsilon^(-1/s)), all s<1, to exp(C epsilon^(-1)) or exp(C epsilon^(-1/2)).

One-dimensional interval (0,L), zero initial state, actual Dirichlet input v at x=L, zero Dirichlet at x=0, measured positive-coordinate derivative at x=0, W^{1,infty} target with w(0)=0. Approximation and control both in C([0,T]) with uniform target-normalized bounds. No input before t=0; includes earliest time.

[Bárcena-Petisco–Zuazua IEEE TAC 10.1109/TAC.2024.3476174, §V Optimality on the cost of approximate controllability; arXiv:2310.00314v3 p.6 and §IV Thm IV.1 (21)–(24)](https://arxiv.org/pdf/2310.00314v3#page=6)

## Result

The one-dimensional Dirichlet heat system on every interval $(0,L)$ and every fixed time $T>0$, with zero initial state, actual Dirichlet actuation at $x=L$, zero Dirichlet data and flux measurement at $x=0$, and every Lipschitz target vanishing at time zero. Both the error and the control cost use the uniform time norm. The upper construction is causal and its control is continuous and flat at time zero.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
