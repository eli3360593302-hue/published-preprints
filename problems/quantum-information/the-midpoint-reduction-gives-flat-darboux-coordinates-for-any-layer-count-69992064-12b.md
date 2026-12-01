# The midpoint reduction gives flat Darboux coordinates for any layer count

[Read the full proof](../../proof-notes/2026-12-01/quantum-information/the-midpoint-reduction-gives-flat-darboux-coordinates-for-any-layer-count-69992064-12b.md)

**Independently checked answer**

## Original problem

For every integer n >= 3, consider the dispersionless long-wave reduction of a two-dimensional ideal, incompressible, sharply stratified fluid in a channel 0 <= z <= h, with n constant layer densities rho_1 < rho_2 < ... < rho_n, n-1 ordered interfaces zeta_1 > zeta_2 > ... > zeta_{n-1}, irrotational bulk flow in every layer, and layer-averaged horizontal velocities ubar_k. Let Sigma be Benjamin's density-weighted vorticity and define the horizontal averaged momentum shear at interface zeta_k by sigma_k = rho_{k+1} ubar_{k+1} - rho_k ubar_k for 1 <= k <= n-1. If the reduction is constructed by vertically integrating the density and weighted-vorticity variables over I_1 = [0,h] and I_j = [0,(zeta_{j-1}+zeta_j)/2] for 2 <= j <= n, does this midpoint-interval procedure yield a natural Hamiltonian formulation of the effective one-dimensional averaged problem in which (zeta_1,...,zeta_{n-1},sigma_1,...,sigma_{n-1}) are flat Darboux coordinates for the reduced Poisson structure, extending the n=4 result where the reduced operator is the constant paired Darboux operator times partial_x?

Boussinesq approximation as in the paper; dispersionless long-wave limit.

[Section 3, Remark 2](https://arxiv.org/abs/2411.15171v1)

## Result

Define $\mathcal D_f=f_x\partial_z-f_z\partial_x$. The sign convention in the argument is Benjamin's equation (2.6),

$$
J_B(A,B)=(-\mathcal D_\rho B,-\mathcal D_\rho A-\mathcal D_\Sigma B),
$$

where $A,B$ are the two components of an ambient smooth covector. For any smooth test function $F$ write $F_i=F(x,\zeta_i(x))$, $F_{z,i}=F_z(x,\zeta_i(x))$, and $D_x$ for differentiation of such traces including the movement of $\zeta_i$. A tangent vector in the sheet coordinates is

$$
\dot\rho=\sum_i\Delta_i\dot\zeta_i\delta_i,
\qquad
\dot\Sigma=\sum_i(\dot\sigma_i\delta_i-\sigma_i\dot\zeta_i\delta_i').
$$

Its pairing with $(A,B)$ is the pairing with the sheet covector

$$
g_i=\Delta_i A_i+\sigma_i B_{z,i},\qquad f_i=B_i . \tag{1}
$$

Conversely, for arbitrary smooth compactly supported sheet covectors, choose disjoint smooth vertical cutoffs identically one close to their respective interfaces and zero close to every other interface and the walls, over the horizontal support in question. On each such neighborhood set $A=g_i/\Delta_i$, $B=f_i$ with constant vertical traces. This gives the required lift. A neighbourhood can be chosen on each compact horizontal support because the gaps are strict. General lifts with nonconstant vertical jets are also covered by (1).

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
