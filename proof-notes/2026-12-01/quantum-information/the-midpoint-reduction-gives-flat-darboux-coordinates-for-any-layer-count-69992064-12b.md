# The midpoint reduction gives flat Darboux coordinates for any layer count

[Research question card](../../../problems/quantum-information/the-midpoint-reduction-gives-flat-darboux-coordinates-for-any-layer-count-69992064-12b.md)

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

## Proof and verification

Original: Camassa, Falqui, Ortenzi, Pedroni and Vu Ho, [*Hamiltonian Aspects of Three-Layer Stratified Fluids*, Remark 5.2](https://doi.org/10.1007/s00332-021-09726-0), and [*A Hamiltonian Set-Up for 4-Layer Density Stratified Euler Fluids*, §3 Remark 2](https://arxiv.org/html/2411.15171v1#S3), chapter DOI [10.1007/978-3-031-59539-4_1](https://doi.org/10.1007/978-3-031-59539-4_1). The original asks whether its midpoint-integral reduction of Benjamin's operator in the dispersionless long-wave regime gives the constant Darboux operator on the interface positions and momentum shears for every layer count. It does. A direct calculation of the tangent and pairing establishes the reduction, and the actual midpoint integrals furnish invertible affine coordinates on this same space.

## Reduction on the sheet variables

Let \(n\ge3\), \(m=n-1\), \(h>\zeta_1>\cdots>\zeta_m>0\), and \(\Delta_i=\rho_{i+1}-\rho_i>0\). Use the leading-order irrotational-layer expressions in source (3.6)–(3.7), with \(\delta_i=\delta(z-\zeta_i(x))\):
\[
\rho=\rho_n-\sum_{i=1}^m\Delta_i H(z-\zeta_i),\qquad
\Sigma=\sum_{i=1}^m\sigma_i\delta_i,\qquad
\sigma_i=\rho_{i+1}\overline u_{i+1}-\rho_i\overline u_i.
\]
This is the source's dispersionless substitution: in each bulk layer vorticity vanishes, the horizontal velocity tends to its layer average and the vertical-velocity contribution to the sheet weight is dropped. The bracket calculation below uses exactly these distributional fields.

Define \(\mathcal D_f=f_x\partial_z-f_z\partial_x\). The sign convention in the argument is Benjamin's equation (2.6),
\[
J_B(A,B)=(-\mathcal D_\rho B,-\mathcal D_\rho A-\mathcal D_\Sigma B),
\]
where \(A,B\) are the two components of an ambient smooth covector. For any smooth test function \(F\) write \(F_i=F(x,\zeta_i(x))\), \(F_{z,i}=F_z(x,\zeta_i(x))\), and \(D_x\) for differentiation of such traces including the movement of \(\zeta_i\). A tangent vector in the sheet coordinates is
\[
\dot\rho=\sum_i\Delta_i\dot\zeta_i\delta_i,
\qquad
\dot\Sigma=\sum_i(\dot\sigma_i\delta_i-\sigma_i\dot\zeta_i\delta_i').
\]
Its pairing with \((A,B)\) is the pairing with the sheet covector
\[
g_i=\Delta_i A_i+\sigma_i B_{z,i},\qquad f_i=B_i . \tag{1}
\]
Conversely, for arbitrary smooth compactly supported sheet covectors, choose disjoint smooth vertical cutoffs identically one close to their respective interfaces and zero close to every other interface and the walls, over the horizontal support in question. On each such neighborhood set \(A=g_i/\Delta_i\), \(B=f_i\) with constant vertical traces. This gives the required lift. A neighbourhood can be chosen on each compact horizontal support because the gaps are strict. General lifts with nonconstant vertical jets are also covered by (1).

The identity \(F\delta_i'=F_i\delta_i'-F_{z,i}\delta_i\) does all the work. The density derivatives are \(\rho_x=\sum_i\Delta_i\zeta_i'\delta_i\) and \(\rho_z=-\sum_i\Delta_i\delta_i\). Therefore \(-\mathcal D_\rho F=-\sum_i\Delta_i D_xF_i\delta_i\). The vorticity derivatives are \(\Sigma_x=\sum_i(\sigma_i'\delta_i-\sigma_i\zeta_i'\delta_i')\) and \(\Sigma_z=\sum_i\sigma_i\delta_i'\). In their action on \(B\), use \(B_x+\zeta_i'B_z\), whose value and vertical derivative on the sheet are \(D_xB_i\) and \(D_xB_{z,i}\). This gives
\[
-\mathcal D_\Sigma B=\sum_i\left(\sigma_iD_x B_i\,\delta_i'-D_x(\sigma_i B_{z,i})\,\delta_i\right).
\]
Consequently \(J_B(A,B)\) is tangent, and its coefficients in sheet variables are
\[
\dot\zeta_i=-D_x f_i,\qquad \dot\sigma_i=-D_x g_i. \tag{2}
\]
This also proves independence of the extension: changing an ambient lift with the same (1) leaves (2) unchanged. Thus the induced operator is \(-\left(\begin{smallmatrix}0&I_m\\I_m&0\end{smallmatrix}\right)\partial_x\), the sign and pairing of (3.29). It is a constant Poisson operator, in the usual Hamiltonian PDE sense on local functionals modulo integrations by parts, with the integral Casimirs retained.

## The actual midpoint projection and invertibility

The nontrivial intervals described in (3.30) are \(I_1=[0,h]\) and \(I_j=[0,c_j]\), \(c_j=(\zeta_{j-1}+\zeta_j)/2\), \(2\le j\le m\). Put \(c_1=h\), \(D_j=\sum_{i=j}^m\Delta_i\). Define the source coordinates by \(\xi_j=\int_{I_j}(\rho-\rho_n)dz\) and \(\tau_j=\int_{I_j}\Sigma dz\). The sheet supports give exactly
\[
\xi_j=-\sum_{i=j}^m \Delta_i(c_j-\zeta_i),\qquad
\tau_j=\sum_{i=j}^m \sigma_i. \tag{3}
\]
Here the summation from 1 applies to the whole-channel interval. At a midpoint, \(\delta_i\) is inside the interval exactly for \(i\ge j\), which fixes the cumulative indexing directly from (3.11). If the last interval label \(I_n\) is taken literally to include an additional midpoint to the bottom wall, that interval lies completely in density \(\rho_n\) and contains no sheet, so both of its baseline-subtracted coordinates vanish. The displayed endpoint in (3.30) itself is the final *interfacial* midpoint and is included in (3).

Set \(d_r=\zeta_{r-1}-\zeta_r\) for \(2\le r\le m\). For \(j\ge2\), (3) becomes \(\xi_j=-\tfrac12D_jd_j-\sum_{r=j+1}^m D_rd_r\). The diagonal is nonzero, so these equations determine all gaps by backward substitution. Then \(\xi_1=-D_1(h-\zeta_1)-\sum_{r=2}^mD_rd_r\) determines the absolute height, and the difference of successive \(\tau_j\)'s recovers each \(\sigma_j\), taking \(\tau_{m+1}=0\). The midpoint projection is an invertible affine map on the sheet data. Its differential thus transports (2), with the moving endpoints already accounted for in (3). In matrix terms, if \((\xi,\tau)=(K\zeta+\mathrm{const},L\sigma)\), the transported operator is \(-\left(\begin{smallmatrix}0&KL^T\\LK^T&0\end{smallmatrix}\right)\partial_x\). Pulling it back by the midpoint inverse gives (2) for every layer count. For \(n=4\) this yields (3.29) with the supports in (3.11), without needing to assume the printed intermediate sum for \(\tau_2\).

## Return to the dispersionless fluid equations

For the no-net-volume-flux background used to specify the layer velocities, let \(\zeta_0=h,\zeta_n=0\), \(\eta_i=\zeta_{i-1}-\zeta_i\), and \(p_i=\rho_i\overline u_i\). For prescribed shears, write \(s_i=\sum_{k<i}\sigma_k\), \(p_i=p_1+s_i\). The condition \(\sum_i\eta_i\overline u_i=0\) uniquely gives \(p_1=-\sum_i (\eta_i/\rho_i)s_i/\sum_i(\eta_i/\rho_i)\). Thus the reduced energy density even before the Boussinesq simplification is
\[
E=\frac12\sum_{i=1}^n\frac{\eta_i}{\rho_i}p_i^2
  +\frac g2\sum_{i=1}^m\Delta_i\zeta_i^2
\]
up to a constant or far-field normalization. The derivative through \(p_1\) contributes zero since \(\sum_i\eta_i p_i/\rho_i=0\). Hence \(E_{\sigma_k}=\sum_{i>k}\eta_i\overline u_i\) and \(E_{\zeta_k}=(\rho_{k+1}\overline u_{k+1}^2-\rho_k\overline u_k^2)/2+g\Delta_k\zeta_k\). Equation (2) gives the continuity equation for the column up to the interface and the difference of the two adjacent hydrostatic momentum equations. In fact, the hydrostatic pressure on layer \(i\) is \(P_i(x,t)-g\rho_i z\), and continuity at \(\zeta_k\) gives \(P_{k+1}-P_k=g\Delta_k\zeta_k\). Subtracting the two conservation laws \((p_i)_t+\partial_x(\rho_i\overline u_i^2/2+P_i)=0\) gives exactly the shear equation. Taking the source's Boussinesq approximation in the kinetic energy and keeping the density jumps in the potential energy changes the Hamiltonian but leaves (2) unchanged. No approximation of the positive density jumps was made in the bracket reduction.

## Prior checks

The 2021 journal paper's Remark 5.2 gives the conjecture and mentions the four-layer verification only. The 2024 chapter/arXiv preprint supplies that calculation and repeats the general question. Falqui–Sforza [arXiv:2505.15225v2](https://arxiv.org/html/2505.15225v2) and the authors' [arXiv:2604.22622v2](https://arxiv.org/html/2604.22622v2) use related Hamiltonian reductions in different layer or spatial settings. The exact title, original preprint and DOI, author's institutional chapter copy, matched author listings and n-layer midpoint/Darboux equivalents including GitHub and Lean were searched. No existing calculation of (1)–(3) or equivalent all-layer midpoint result was located. The signs of the distributional calculation use (2.6) and match the final displayed (3.29). Any apparent reversal in intermediate (3.22) is avoided by this direct computation from (2.6).
