# Orientation resets control axial drift and Taylor dispersion in a Poiseuille strip

[Research question card](../../../problems/open-systems/orientation-resets-control-axial-drift-and-taylor-dispersion-in-a-poiseuille-strip-3954b5a2-da0.md)

## Original problem

Does orientation-only resetting alter upstream swimming and Taylor dispersion in the Poiseuille-flow active Brownian particle of the explicitly cited Peng–Brady model?

Planar pressure-driven strip, spherical ABP with strictly positive translational and rotational diffusivities, original shear angular drift and reflecting no-flux walls. Full position retained; independent Poisson angular resets to a specified fixed heading.

[§IV p.10 paragraph before first passage, citing Peng–Brady Phys. Rev. Fluids 5 073102, equations (18)–(20),(24),(25)](https://arxiv.org/pdf/2405.06769#page=10)

## Result

Orientation resets control axial drift and Taylor dispersion in a Poiseuille strip.

The referenced spherical planar active Brownian particle in a straight Poiseuille strip, with positive translational and rotational diffusivities $D_T,D_R>0$, propulsion $v>0$, and half-width $h>0$. The source's width is $H=2h$. The flow is $U(y)=U_c(1-y^2/h^2)$, $U_c\ge0$. There is no wall torque or added wall friction. The position has normal reflection, which realizes the source's no-flux wall and leaves the axial coordinate unchanged. The angle alone jumps to a fixed $\theta_0$ at independent Poisson rate $\gamma\ge0$. No coordinate is returned spatially at these jumps.

## Proof and verification

Resetting only the heading in the Peng–Brady channel can increase or decrease upstream swimming. With fast resets to a parallel or antiparallel heading, the axial drift tends to the mean fluid speed plus or minus the propulsion speed. Both headings tend to the same passive Taylor dispersion. At finite reset rates the original shear and propulsion still couple through the cross-sectional process, for which we give exact drift and dispersion formulas. [Baouche et al., arXiv:2405.06769, §IV p. 10](https://arxiv.org/pdf/2405.06769#page=10), [Peng–Brady, Phys. Rev. Fluids 5, 073102](https://zhiweipeng.com/assets/pdf/PB2020-PRF.pdf#page=9)

**Scope.** The referenced spherical planar active Brownian particle in a straight Poiseuille strip, with positive translational and rotational diffusivities \(D_T,D_R>0\), propulsion \(v>0\), and half-width \(h>0\). The source's width is \(H=2h\). The flow is \(U(y)=U_c(1-y^2/h^2)\), \(U_c\ge0\). There is no wall torque or added wall friction. The position has normal reflection, which realizes the source's no-flux wall and leaves the axial coordinate unchanged. The angle alone jumps to a fixed \(\theta_0\) at independent Poisson rate \(\gamma\ge0\). No coordinate is returned spatially at these jumps.

## 1. Retaining the shear and wall in the reset process

Let \(Z=(Y,\Theta)\in[-h,h]\times\mathbb S^1\) be the cross-sectional state. The actual longitudinal drift and cross-sectional generator are
$$
F(y,\theta)=U(y)+v\cos\theta,\quad
L_\gamma f=
D_T f_{yy}+v\sin\theta\, f_y
 +D_R f_{\theta\theta}-\tfrac12 U'(y)f_\theta
 +\gamma\bigl(f(y,\theta_0)-f(y,\theta)\bigr).
\tag{1}
$$
The domain has Neumann conditions in \(y\) and angular periodicity. The shear sign is Peng–Brady's angular drift \(+\omega/2\), with vorticity \(\omega=-U'\). The axial Brownian increment of variance rate \(2D_T\) is independent of the noises driving \(Z\). Equation (1) therefore corresponds to the same reflected particle and shear as the cited nonreset problem. The new kernel preserves the cross-stream coordinate on each angular reset. [Peng–Brady Eqs. (18)–(20), (24), (25) and Appendix B](https://zhiweipeng.com/assets/pdf/PB2020-PRF.pdf#page=11)

For each \(\gamma\) the cross-sectional process has a unique invariant law \(\pi_\gamma\). In fact its exponential total-variation mixing estimate is uniform when \(\gamma\) varies over all nonnegative rates and \(U_c\) over any fixed bounded interval. A convenient comparison keeps the real angle reset clock but removes the bounded cross-stream and shear drifts, so that the reference consists of independent reflected Brownian motion in \(y\) and angular Brownian motion with resets. At time one its transition kernel minorizes \(\varepsilon\nu_\gamma\) for a fixed \(\varepsilon>0\) and a measure \(\nu_\gamma\) independent of the initial state. The Neumann heat kernel in \(y\) has a positive lower bound. When \(\gamma\le1\), use the no-reset angular heat kernel with survival probability at least \(e^{-1}\). When \(\gamma\ge1\), use a first angle reset by time \(1/2\), an event of probability at least \(1-e^{-1/2}\) on which the final angular law has forgotten the initial angle. This gives the required reference minorization even though its reference measure can depend on the reset rate.

Adding the two bounded drifts in (1) by Girsanov, conditional on the reset clock, preserves its independent Poisson law. Denote the finite-time path likelihood relative to the reference by \(Z_{\rm RN}\). Bounded drifts in both nondegenerate Brownian directions give a uniform bound on \(\mathbb E_{\rm ref} Z_{\rm RN}^{-1}\) via the exponential martingale. Cauchy–Schwarz yields for every measurable final-state set \(A\)
$$
P_1^\gamma(x,A)\ \ge c\,\big(P_1^{\rm ref}(x,A)\big)^2
 \ \ge c\varepsilon^2\nu_\gamma(A)^2 .
\tag{2}
$$
For each \(A\), either its reference mass or its complement has mass at least one half. The corresponding actual probability is then uniformly bounded below, for every initial state. This gives a strictly contracting Dobrushin coefficient for \(P_1^\gamma\), uniform in the claimed range, and proves the invariant law and mixing statement. The invariant law has full support since the reference gives positive mass to every open set and (2) preserves positivity. Equation (2) is the estimate that permits passing to a fast reset limit *inside* an integral over all lags.

## 2. Exact effective drift and diffusion at finite rate

Write \(P_t^\gamma\) for the actual cross-sectional semigroup and \(f=F-\pi_\gamma(F)\). The effective drift, the axial dispersion coefficient, and an exact cell representation are
$$
U_{\rm eff}^\gamma=\pi_\gamma(F),\qquad
D_{\rm eff}^\gamma=D_T+\int_0^\infty
      \pi_\gamma(f\,P_t^\gamma f)\,dt
  =D_T+\pi_\gamma(f\chi),\qquad
\chi=\int_0^\infty P_t^\gamma f\,dt,\quad -L_\gamma\chi=f.
\tag{3}
$$
The last solution has mean zero and the same reflecting/periodic generator domain. These formulas can be evaluated via cross-section transition kernels, since the errors from truncating the dispersion integral and replacing \(\pi_\gamma\) by a late-time evolved state decay exponentially by (2). A direct probabilistic proof starts at stationarity. The spatial displacement is \(\int_0^t F(Z_a)da+\sqrt{2 D_T}B_t\); independence of \(B_t\) gives its variance as \(2D_Tt+2\int_0^t(t-a)\pi_\gamma(f P_a^\gamma f)\,da\). Integrable mixing proves the stated dispersion as the limit of variance divided by \(2t\). For any other starting state, the integrand at entry time \(u\) and lag \(a\) differs from the stationary covariance by \(O(e^{-cu}e^{-ca})\). This follows by first bounding \(P_a^\gamma f\) by its exponential mixing error, then comparing the distribution at \(u\) with \(\pi_\gamma\). The double-integrated difference stays bounded, so both effective coefficients describe any initial point.

The angular first harmonic gives a separate exact identity for swimming relative to the fluid seen by the particle:
$$
U_{\rm eff}^\gamma-\pi_\gamma(U)
 =v\pi_\gamma(\cos\theta)
 =\frac{v\gamma\cos\theta_0}{D_R+\gamma}
 -\frac{vU_c}{h^2(D_R+\gamma)}\,\pi_\gamma(Y\sin\Theta).
\tag{4}
$$
It follows by integrating \(L_\gamma\cos\theta\) against \(\pi_\gamma\). The second term retains the shear-induced correlation between cross-stream position and orientation. Simply adding the free angular-reset drift to the unreset flow would omit that term and would generally use the wrong cross-sectional fluid average.

## 3. The fast-reset limit retains the actual reflected spatial dynamics

At fixed positive observation time the angle concentrates at \(\theta_0\) as \(\gamma\to\infty\), uniformly in the initial state. One can condition on the time since the last angle reset. The post-reset angular Brownian increment has mean magnitude \(O(\sqrt a)\) at age \(a\), and the shear drift is \(O(a)\) uniformly. The no-reset part has probability \(e^{-\gamma t}\). These estimates also show
$$
\mathbb E\int_0^T|e(\Theta_t)-e(\theta_0)|dt\longrightarrow0
$$
for each fixed \(T\), uniformly in the initial state. Couple the reflected cross-stream process to one driven by the same translational Brownian motion, with constant cross drift \(v\sin\theta_0\). The difference of the common-noise paths has finite variation. In the absolute-value difference equation, reflection contributes only a nonpositive term, since the higher path touching \(h\) or lower path touching \(-h\) can only decrease their separation. Therefore the uniform path discrepancy is bounded by \(v\int_0^T|\sin\Theta_t-\sin\theta_0|dt\) for a common starting \(y\). This proves convergence on each finite time interval of the true lateral dynamics. The limiting generator and invariant density are
$$
\overline L=D_T\partial_y^2+v\sin\theta_0\,\partial_y,\quad
\rho(y)=\frac{\exp((v\sin\theta_0/D_T)y)}{\int_{-h}^h\exp((v\sin\theta_0/D_T)z)\,dz}.
\tag{5}
$$
By compactness, finite-time convergence, and uniqueness of the invariant law for (5), the actual invariant law \(\pi_\gamma\) tends weakly to \(\rho(y)dy\,\delta_{\theta_0}\). To pass the diffusion coefficient to the limit, use the same path coupling at a fixed lag started in \(\pi_\gamma\), followed by (2) as a uniform integrable envelope for the covariance. Thus
$$
\begin{split}
U_{\rm eff}^\infty &=v\cos\theta_0+\overline U,\qquad
\overline U=\int_{-h}^h U(y)\rho(y)\,dy,\\
D_{\rm eff}^\infty &=D_T+D_T\int_{-h}^{h}|\overline\chi'(y)|^2\rho(y)\,dy,\qquad
\overline\chi'(y)=-\frac1{D_T\rho(y)}
 \int_{-h}^y\rho(z)(U(z)-\overline U)\,dz .
\end{split}
\tag{6}
$$
The latter expression is obtained by solving \(-\overline L\overline\chi=U-\overline U\) with reflecting boundary conditions. It is also the covariance integral in (3) for the limiting process, by integration by parts in divergence form.

For \(\theta_0=0\) or \(\pi\), the density is uniform and (6) reduces to
$$
U_{\rm eff}^\infty=\tfrac23 U_c\ \pm v,\qquad
D_{\rm eff}^\infty=D_T+\frac{8U_c^2h^2}{945D_T}.
\tag{7}
$$
To check the numerical constant, in \(z=y/h\) the physical derivative of the cell solution is \(-U_ch(z-z^3)/(3D_T)\); its squared uniform average, multiplied by \(D_T\), uses \(1/3-2/5+1/7=8/105\). Thus the same limiting dispersion coexists with opposite changes in directed swimming. For an arbitrary fixed flow strength the unreset relative swim \(v\pi_0(\cos\theta)\) lies strictly inside \((-v,v)\) because the unreset invariant law has full support. Equation (6) then gives both strict enhancement and strict suppression of fluid-relative upstream swimming at sufficiently large **finite** reset rates, depending on whether the heading reset is antiparallel or parallel.

## 4. Absolute drift and dispersion can change at the same strictly positive flow

Absolute axial drift includes the fluid average, which also changes if the reset changes the lateral profile. For a same-flow sign comparison, fix any \(\gamma>0\) and take the flow arbitrarily weak but strictly positive. At \(U_c=0\) the two choices \(\theta_0=0,\pi\) have drifts \(\pm v\gamma/(D_R+\gamma)\), while the unreset drift is zero. Finite-time kernels vary continuously with \(U_c\) by Girsanov with the uniformly bounded shear difference; the same geometric estimate (2) then gives continuity of both \(\pi_\gamma\) and the coefficients (3). Hence, with all parameters except the reset rule identical, the antiparallel rule makes the total drift negative and strictly below the no-reset drift, while the parallel rule makes it positive and strictly above the no-reset drift, for all sufficiently small \(U_c>0\).

At zero flow and these two headings, the longitudinal propulsion covariance follows from the exact first and second angular moments. The dispersion is
$$
D_{\rm eff}^\gamma(0)-D_T=
 \frac{v^2}{D_R+\gamma}
 \left[\frac12\left(1+\frac{\gamma}{4D_R+\gamma}\right)
       -\left(\frac{\gamma}{D_R+\gamma}\right)^2\right].
\tag{8}
$$
It is strictly below the no-reset value \(v^2/(2D_R)\) for each \(\gamma>0\). Indeed for \(x=\gamma/D_R>0\), the first term in brackets is \((x+2)/(x+4)<(x+1)/2\), and the subtracted term is nonnegative. Continuity therefore gives strict dispersion suppression at the same sufficiently weak, nonzero Poiseuille flow. Equations (3)–(7) give the exact finite-rate response and its fast-reset limit even away from this small-flow sign example.

## Prior scope

Peng and Brady gave the unreset drift and Taylor coefficient in the referenced planar flow. Baouche et al. gave the free-space angle-reset angular moments underlying (8). The finite-rate coupled kernel (1), uniform reset-rate mixing (2), and limit through the full cross-sectional covariance (6) keep the physical shear and wall while answering the directional implication in the public question. The free angular first harmonic of #27388 Eq. (1) is used in (4) and (8); the new shear term is supplied by the actual generator instead of replacing the channel motion by free angular dynamics. [Peng–Brady](https://doi.org/10.1103/PhysRevFluids.5.073102), [Baouche et al.](https://arxiv.org/pdf/2405.06769#page=5)
