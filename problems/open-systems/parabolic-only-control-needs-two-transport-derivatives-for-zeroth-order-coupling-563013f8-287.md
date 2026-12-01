# Parabolic-only control needs two transport derivatives for zeroth-order coupling

[Read the full proof](../../proof-notes/2026-12-01/open-systems/parabolic-only-control-needs-two-transport-derivatives-for-zeroth-order-coupling-563013f8-287.md)

**Independently checked answer**

## Original problem

Let \mathbb T=\mathbb R/(2\pi\mathbb Z), let ω⊂\mathbb T be a nonempty open set, and let ℓ(ω) denote the supremum of the lengths of connected components of \mathbb T\setminus ω. Fix real constants d>0, a'≠0, k_{12}≠0 and arbitrary real constants a_{21}, a_{22}, k_{11}, k_{21}, k_{22}, and fix T>ℓ(ω)/|a'|. Consider the periodic system ∂_t h+a'∂_x h+k_{11}h+k_{12}p=0, ∂_t p-d∂_x^2p+a_{21}∂_x h+a_{22}∂_x p+k_{21}h+k_{22}p=1_ω u on (0,T)×\mathbb T, with real scalar control u∈L^2((0,T)×ω), extended by zero outside ω. Every initial state in H^2(\mathbb T)×L^2(\mathbb T) can be driven to (h(T),p(T))=(0,0), whereas some initial states in L^2(\mathbb T)×L^2(\mathbb T) cannot. Does every initial state (h(0),p(0))∈H^1(\mathbb T)×L^2(\mathbb T) admit such a control, or, as conjectured, does there exist an initial state in this intermediate space that cannot be driven to zero?

[Section 5.1, Control properties of 2 × 2 systems: statements](https://arxiv.org/abs/2301.00471v1)

## Result

Proposition 5.2 explicitly places the $H^2$ sufficient branch at $a_{12}=0,\ k_{12}\ne0$. The following paragraph refers to that branch using $a_{21}=0,\ k_{21}\ne0$, also in the preprint. The stated $H^1$ question for the zeroth-order-input branch is settled for all $a_{21},k_{21}$ by (1), including $a_{21}=0,k_{21}\ne0$. Reading only the printed restriction on $a_{21},k_{21}$ without imposing the stated branch cannot give a universal negative answer, since the proposition itself proves control for every $H^1\times L^2$ datum when $a_{12}\ne0$ and $k_{12}\ne0$. The modal criterion handles both index readings.

Koenig–Lissy, [arXiv:2301.00471v1, §5.1, following Proposition 21](https://arxiv.org/html/2301.00471v1#S5.SS1), retained after Proposition 5.2, p. 31, in the [published 2026 paper](https://doi.org/10.5802/aif.3787). For the parabolic-only control problem and $a_{12}=0,\ k_{12}\ne0$, arbitrarily long finite time and even whole-torus $L^2$ control cannot null-control any $L^2\times L^2$ initial pair whose first coordinate lies outside $H^2$. By Proposition 5.2, for the stated local control set and $T>\ell(\omega)/|a'|$, $H^2\times L^2$ is exactly the space of controllable data. The printed indices in the follow-up paragraph are addressed in Section 3.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
