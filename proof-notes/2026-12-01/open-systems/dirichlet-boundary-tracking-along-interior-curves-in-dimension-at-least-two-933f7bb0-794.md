# Dirichlet boundary tracking along interior curves in dimension at least two

[Research question card](../../../problems/open-systems/dirichlet-boundary-tracking-along-interior-curves-in-dimension-at-least-two-933f7bb0-794.md)

## Original problem

Can simultaneous approximate tracking by a Dirichlet boundary control be formulated directly along prescribed interior space-time curves in every dimension d>=2, or must the formulation use moving spatial hypersurfaces?

Zero initial state, one nonempty open fixed boundary patch controlling genuine Dirichlet data, bounded smooth connected domain; uniformly parabolic smooth analytic coefficients as in the source and any finitely many continuous interior trajectories, which may collide. Target temperature in the original L2 time norm independently at each trajectory where compatible.

[Apraiz–Bárcena-Petisco–Muñoz-Matute 2603.28449v2 §6 Higher dimensions, p.26 lines 1668–1675, trajectory formulation from §1 and §4](https://arxiv.org/pdf/2603.28449v2#page=26)

## Result

Every bounded smooth connected Euclidean domain of dimension $d\ge2$, every nonempty relatively open fixed boundary control patch, every finite time horizon, and scalar uniformly parabolic equations with smooth coefficients extending to a neighborhood of the closed cylinder, including the source's real analytic varying-coefficient class. With zero initial state, one $L^2$ Dirichlet actuator on that patch can independently approximate every $L^2$ temperature history along any finite family of continuous interior paths which are distinct almost everywhere. The exact output closure for colliding paths is given below.

## Proof and verification

**Scope.** Every bounded smooth connected Euclidean domain of dimension \(d\ge2\), every nonempty relatively open fixed boundary control patch, every finite time horizon, and scalar uniformly parabolic equations with smooth coefficients extending to a neighborhood of the closed cylinder, including the source's real analytic varying-coefficient class. With zero initial state, one \(L^2\) Dirichlet actuator on that patch can independently approximate every \(L^2\) temperature history along any finite family of continuous interior paths which are distinct almost everywhere. The exact output closure for colliding paths is given below.

**Original question.** Apraiz–Bárcena-Petisco–Muñoz-Matute, *Tracking controllability on moving targets for parabolic equations*, §6, “Higher dimensions.” The source asks whether the original 1D moving observation problem in higher dimension should be formulated on curves or on moving spatial hypersurfaces. Their motivations and §4 prescribe the observation along \(t\mapsto h(t)\) in the \(L^2(0,T)\) metric. The same trajectory formulation works in every \(d\ge2\), and imposes no one-or-two-trajectory limit. A moving sheet may also be tracked under an explicit connectivity condition. Tracking two nested closed hypersurfaces can already fail for the heat equation with the whole boundary available. [Original §1, §4 and §6](https://arxiv.org/pdf/2603.28449v2#page=26).

## 1. The exact curve formulation

Write the original-type scalar equation as

$$
Py:=\partial_t y-\nabla\cdot(a(t,x)\nabla y)
+b(t,x)\cdot\nabla y+c(t,x)y=0,
\qquad y(0,x)=0,\qquad y|_{\partial\Omega}=u\mathbf1_\Gamma .
$$

The matrix \(a\) is symmetric and uniformly positive definite. Absorbing the spatial derivatives of \(a\) into the first-order coefficient puts the source's non-divergence form in this notation. The coefficients are real. The proof needs smoothness only to use the classical Dirichlet Green function, its boundary derivative, and the horizontal unique continuation theorem.

Let \(\gamma_i:[0,T]\to\Omega\) be continuous, \(1\le i\le m<\infty\), and let \(y_u\) be the genuine Dirichlet solution. Define

$$
(Ku)_i(t)=y_u(t,\gamma_i(t)),\qquad
K:L^2((0,T)\times\Gamma)\longrightarrow L^2(0,T;\mathbb R^m).
$$

The exact closure of the range is

$$
\overline{\operatorname{ran}K}
=\{w\in L^2(0,T;\mathbb R^m):
w_i(t)=w_j(t)\ \text{for a.e. }t\text{ with }\gamma_i(t)=\gamma_j(t)\}.
\tag{1}
$$

The minimum distance of all the paths to the boundary is positive by compactness. Mutual separation at every time is unnecessary. In particular any finite number of simultaneous independent targets is allowed when they refer to distinct points almost everywhere.

## 2. Genuine boundary duality for the moving sources

Let \(P^*=-\partial_t-\nabla\cdot(a\nabla)-\nabla\cdot(b\,\cdot)+c\) be the formal backward adjoint. For \(f\in L^2(0,T;\mathbb R^m)\), define the spacetime source by

$$
\langle \mu_f,\varphi\rangle
=\int_0^T\sum_{i=1}^m f_i(s)\varphi(s,\gamma_i(s))\,ds .
$$

Let \(G^*(t,x;s,\xi)\), \(t<s\), be the adjoint's zero-Dirichlet Green function. The solution with terminal value zero and homogeneous Dirichlet boundary is

$$
p_f(t,x)=\int_t^T\sum_{i=1}^m f_i(s)G^*(t,x;s,\gamma_i(s))\,ds.
\tag{2}
$$

It is locally smooth away from the graphs of the paths, where its distributional equation is homogeneous. It is an \(L^1\) function on all of spacetime, including near the graphs: the spatial integral of \(|G^*(t,\cdot;s,\xi)|\) is uniformly bounded for \(0<s-t\le T\), and \(\sum_i\|f_i\|_{L^1}<\infty\). This guarantees that a remaining value supported only on those graphs cannot be a nonzero singular distribution.

For clarity, the two kernel estimates used here are the bounded spatial integral of the usual Gaussian bound and the off-diagonal estimate on its boundary conormal:

$$
|\partial_{\nu_a,x}G^*(t,x;s,\xi)|
\le C(s-t)^{-(d+1)/2}
\exp\!\left(-c_0\delta^2/(s-t)\right),
\quad x\in\partial\Omega,\quad \operatorname{dist}(\xi,\partial\Omega)\ge\delta>0.
\tag{3}
$$

They follow from the classical smooth-coefficient Dirichlet Green construction. For the bounds, compare the positive Dirichlet Green function to the full-space fundamental solution of the extended operator, whose Gaussian estimate is (2.3) in the cited parabolic approximation work. One may shift the bounded zero-order term for this comparison. Integrating that Gaussian gives the stated spatial \(L^1\) bound. In a boundary cylinder of radius comparable to \(\min(\sqrt{s-t},\delta,r_0)\) about \(x\), the Dirichlet boundary value is zero, the spatial source is at least \(\delta/2\) away, and the time lag is comparable to \(s-t\). A scaled boundary gradient estimate bounds the derivative by the local supremum times the inverse radius, yielding (3) for small lags. Smoothness and compactness away from zero lag give the bound for the remaining lags. [Full-space Gaussian bound, Enciso–García-Ferrero–Peralta-Salas (2.3)](https://arxiv.org/pdf/1710.03782v2#page=7), [boundary Schauder estimate, App. B.1](https://doi.org/10.1112/jlms.12545).

The source and boundary kernel return is exact. For smooth compactly supported boundary trials, Green's formula gives

$$
\int_0^T\sum_i f_i(t)y_u(t,\gamma_i(t))\,dt
=-\int_{(0,T)\times\Gamma}u\,\partial_{\nu_a}p_f ,
\tag{4}
$$

where \(\partial_{\nu_a}=\nu\cdot a\nabla\) and the minus sign uses the outward normal. One proof is to use smooth spatial mollifications of the source uniformly inside \(\Omega\), apply Green's formula to their adjoints with zero boundary values, and pass to the limit. For the left side, \(y_u\) is continuous on the compact path region. For the right side (3) provides an integrable dominating kernel and continuity in \(\xi\). For ordinary Dirichlet solutions the same Green kernel formula represents \(y_u(s,\xi)\) by integration of the boundary conormal in (3) against \(u\); this is first checked for smooth controls and then extends by density. Uniform positive distance of all \(\xi=\gamma_i(s)\) makes the kernel an \(L^1\) time convolution bound, so these genuine point traces are in \(L^2_t\) and \(K\) is bounded. Thus (4) holds on the original full \(L^2\) control space, with \(K^* f=-\partial_{\nu_a}p_f|_\Gamma\).

## 3. Connectivity removes every obstruction except collisions

Suppose \(K^*f=0\). The adjoint has zero Dirichlet and conormal traces on the fixed open patch. The source graphs lie strictly inside \(\Omega\), so \(p_f\) is smooth up to this patch at positive times away from \(T\). Extend it by zero across a small portion of the patch, using the coefficient extension. Green's formula with both zero traces shows that the spatial extension solves the homogeneous equation in that neighborhood in the distributional sense. Its regular representative therefore vanishes on an exterior open set at each time.

Use horizontal parabolic unique continuation. On \(0<t<T\) remove the closed union of graphs of the paths from the open spacetime domain, and attach the preceding exterior neighborhood. The adjoint satisfies the homogeneous equation there. For each \(t\), removing finitely many interior points from a connected open subset of \(\mathbb R^d\), \(d\ge2\), leaves it path connected. For example one can perturb each segment of a polygonal interior path near any of the finitely many forbidden points to avoid them. The horizontal slice containing the exterior zero region therefore reaches every interior point outside those graphs. The horizontal unique continuation theorem yields

$$
p_f(t,x)=0\qquad (0<t<T,\ x\ne\gamma_i(t)\text{ for all }i).
$$

This principle is stated for both the forward and backward uniformly parabolic operators in Enciso–García-Ferrero–Peralta-Salas, Theorem 2.1. The coefficients here and their formal adjoints have its regularity. For constant coefficients it is also immediate from their local spatial analyticity. It is the same zero-extension mechanism as the original flux-tracking adjoint, with the additional slice connectivity paid for the moving interior source. [Horizontal unique continuation, Theorem 2.1](https://arxiv.org/pdf/1710.03782v2#page=7).

The graphs have zero spacetime Lebesgue measure by slicing. Formula (2) lives in \(L^1\), hence the adjoint is the zero distribution. Its equation gives \(\mu_f=0\). Thus for almost every \(t\)

$$
\sum_{i:\gamma_i(t)=x} f_i(t)=0
\quad\text{for every different spatial point }x\text{ among the paths at }t.
\tag{5}
$$

The pointwise-in-time assertion follows by testing against products of smooth time tests and a countable dense family of spatial tests on a fixed compact path support, then using distinct spatial point masses. Conversely (5) gives \(\mu_f=0\) and \(K^*f=0\) by (2)–(4). The pointwise compatible \(w\) of (1) annihilate all such \(f\). If a pair \(w_i,w_j\) differs on a positive-measure collision set \(E\), the choice \(f_i=\mathbf1_E(w_i-w_j), f_j=-f_i\), with all other coefficients zero, satisfies (5) but has positive pairing with \(w\). Hence orthogonal complementation proves (1), with no assumption about a uniform gap between the paths. The mechanism also explains the different 1D answer: deleting an interior point can split a time slice and block this continuation.

## 4. Spatial sheets can work, and can obstruct independent tracking

The same argument applies when the output on each time slice is the temperature on a finite family of smoothly moving compact embedded sheets in the interior, with \(L^2\) surface-time targets, provided the complement of their union in \(\Omega\) is connected for each time. Here the sheets may have a boundary, may have any spatial dimension below \(d\), and are assumed pairwise disjoint on each slice for unrestricted targets. Their spacetime union is closed and lies a positive distance from the actuator. In (2) replace the finite sum of point sources by the finite surface measures \(f_i(s,\xi)d\sigma_{i,s}(\xi)\). Cauchy–Schwarz and the uniformly finite areas give a time-integrable total variation. The same Green bound yields an \(L^1\) state and control-to-surface-trace boundedness. Horizontal continuation kills the state off the sheets. The sheets have zero spacetime volume, so the adjoint source is zero, and disjointness makes each surface density zero. This proves density for this geometry.

In contrast, take the constant-coefficient heat equation on \(B_3\subset\mathbb R^d\), with observations on the two fixed spheres \(S_1=\partial B_1\) and \(S_2=\partial B_2\), and allow every point of \(\partial B_3\) to be controlled. Choose a nonzero \(f_1(t)\in C_c^\infty(0,T)\), spatially constant on \(S_1\). Solve the backward heat equation in \(B_2\) with source \(f_1\sigma_{S_1}\), zero Dirichlet boundary, and terminal zero. This is an energy solution since the surface source acts on \(H_0^1(B_2)\) by the ordinary trace theorem. It has a smooth normal trace near \(S_2\) with \(f_2=\partial_{\nu_{B_2}}p|_{S_2}\in L^2\), for example by (3) on the annulus separating the two spheres. Extend \(p\) by zero to \(B_3\). The zero Dirichlet trace across \(S_2\) and spatial Green's identity give the exact extended source

$$
-\partial_t p_{\rm ext}-\Delta p_{\rm ext}
= f_1\sigma_{S_1}+f_2\sigma_{S_2}.
$$

The plus sign is the jump contribution of \(-\Delta\) for the outward normal from \(B_2\). This nonzero dual datum has zero observation on the entire exterior boundary \(\partial B_3\). It therefore annihilates all simultaneous temperature observations on the two spheres under the genuine boundary control. The trajectory result in (1) has no such geometric obstruction.

## 5. Prior scope

Enciso–García-Ferrero–Peralta-Salas supply the horizontal continuation ingredient and their global Runge and hot-spot theorems use related complement geometry. Those theorems choose global homogeneous solutions or free whole-space initial data rather than imposing zero initial state and a single fixed boundary patch. The present dual calculation pays those constraints and gives the exact closure for the actual temperature profiles, not only hot-spot positions. Dharmatti–Greeshma's 2026 finitely many observations use a Cahn–Hilliard model with different actuation. [Enciso–García-Ferrero–Peralta-Salas, Theorems 1.1–1.3 and 7.2](https://arxiv.org/abs/1710.03782), [Dharmatti–Greeshma](https://arxiv.org/abs/2611.33547).
