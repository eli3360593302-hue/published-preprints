# Exact zero terminal states under finite sample-and-hold heat control

[Research question card](../../../problems/open-systems/exact-zero-terminal-states-under-finite-sample-and-hold-heat-control-3b4148f6-dfc.md)

## Original problem

Determine whether the original finite sample-and-hold approximation of the optimal heat tracking problem can retain the prescribed initial datum and exact zero terminal state proposed under Terminal constraints.

Original homogeneous Dirichlet heat flow on bounded C2 domain, piecewise constant L2 spatial controls on uniform finite time grid, fixed spatial mask omega, and exact zero terminal state from arbitrary prescribed initial datum. General finite partitions can strengthen the result.

[Trélat–Wang–Zhang 15M1040670 §1.4 Terminal constraints pp.2794–2795, using original sampled-data control (1.14)–(1.15). arXiv:1509.05932v1 p.7.](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=8)

## Result

For the fixed terminal condition proposed in Trélat–Wang–Zhang §1.4, every finite sample-and-hold mesh with a strictly localized actuator has an empty feasible set for each nonzero initial state on a connected domain. The exact classification extends to moving masks on finite partitions and to disconnected spatial domains. If the actuator is full measure, the original sample-and-hold and impulse optimizations with exact prescribed endpoints converge to the continuous tracking optimum in control, state and cost. The already published localized finite-impulse obstruction is credited as prior.

## Proof and verification

**Scope.** For the fixed terminal condition proposed in Trélat–Wang–Zhang §1.4, every finite sample-and-hold mesh with a strictly localized actuator has an empty feasible set for each nonzero initial state on a connected domain. The exact classification extends to moving masks on finite partitions and to disconnected spatial domains. If the actuator is full measure, the original sample-and-hold and impulse optimizations with exact prescribed endpoints converge to the continuous tracking optimum in control, state and cost. The already published localized finite-impulse obstruction is credited as prior.

**Original question.** Trélat–Wang–Zhang ask in §1.4, under “Terminal constraints,” whether the analysis can extend to a specified arbitrary \(y(0)=y_0\in L^2(\Omega)\) and fixed \(y(T)=0\). They explain the difficulty through a lack of regularity of the terminal costate. Their sample-and-hold approximation (1.14)–(1.15) keeps the physical heat flow continuous in time and constrains the controls to be constant on the cells of a uniform finite time mesh. The exact terminal constraint can already fail at feasibility, independently of the choice of costate. [SICON 54(5), §1.4, pp. 2794–2795](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=8), [arXiv:1509.05932v1](https://arxiv.org/pdf/1509.05932v1#page=7).

## 1. The exact one-cell equation

Let \(L=-\Delta_D\) on \(X=L^2(\Omega)\), \(S(s)=e^{-sL}\), and \(Q(s)=L^{-1}(I-S(s))\); \(L\) has a strictly positive lower spectral bound. On a cell of duration \(s>0\), under a constant forcing \(f\in X\) already multiplied by its actuator indicator, the physical state evolves by
$$
x_{\rm end}=S(s)x_{\rm start}+Q(s)f .
$$
Both terms belong to \(D(L)\) for all \(x_{\rm start},f\in X\). If \(x_{\rm end}=0\), applying \(L\) gives an equality in \(X\):
$$
f=S(s)f-LS(s)x_{\rm start}
 =S(s/2)\bigl(S(s/2)f-LS(s/2)x_{\rm start}\bigr). \tag{1}
$$
The right side is spatially real analytic on each connected component. For completeness, for \(v\in X\) a heat-smoothed state \(S(r)v\), \(r>0\), is the restriction at \(b=0\) of the harmonic function
$$
\sum_k e^{-r\lambda_k}\cosh(b\sqrt{\lambda_k})\langle v,\phi_k\rangle\phi_k(x)
$$
in \((x,b)\), where \(L\phi_k=\lambda_k\phi_k\). On bounded \(b\)-intervals the series and its termwise weak \(\partial_b^2\), \(L\) derivatives converge in \(L^2\), by the exponential spectral factor. The function is distributionally harmonic in the interior and hence analytic there. Its trace at \(b=0\) agrees with \(S(r)v\) by continuity of the series in the spatial \(L^2\)-norm.

If the actuator misses a positive-measure part of a component, the forcing vanishes there almost everywhere. An analytic function with a positive-measure zero set on a connected open set is identically zero. Thus \(f=0\) on that component, and injectivity of \(S(s)\) gives \(x_{\rm start}=0\) there. If the actuator covers the component up to null sets, every \(x_{\rm start}\in X\) supported there can instead be driven to zero by
$$
f=-\frac{L}{e^{sL}-I}x_{\rm start},\qquad \|f\|_X\le s^{-1}\|x_{\rm start}\|_X. \tag{2}
$$
This multiplier is bounded on \(X\), including rough initial data.

Apply (1) backwards from the last cell through any finite partition. On a component missed in positive measure on every cell, terminal zero forces every cell forcing and the initial datum to vanish. On a component fully covered by at least one cell, let the system evolve freely up to such a cell, apply (2), and set the subsequent controls to zero. Allowing different full-coverage cells on different components leaves the input in \(L^2\): the minimum cell duration is positive and the heat flow preserves the orthogonal decomposition into components. The exactly null-controllable subspace is therefore the direct sum of \(L^2\) on the components that are fully covered on at least one cell. For a fixed actuator on connected \(\Omega\), this is either all of \(X\), when \(|\Omega\setminus\omega|=0\), or \(\{0\}\). Increasing the number of cells with arbitrarily small positive mesh leaves the negative conclusion unchanged.

In particular one can take an initial Dirichlet eigenfunction and a proper actuator interval with a genuine open complement; the continuous fixed-endpoint problem is feasible by classical internal heat null controllability and every finite literal sampled problem is infeasible. The proof also gives the exact setting for steering to a free trajectory \(S(T)z_0\): apply the zero-target result to \(y_0-z_0\).

## 2. The full-actuator case of the optimal tracking approximation

Here the mask is one almost everywhere. For \(T>0\), fixed \(y_0\in X\) and \(y_d\in L^2(0,T;X)\), use the same cost
$$
J(y,u)=\tfrac12\|y-y_d\|_{L^2_tX}^2+\tfrac12\|u\|_{L^2_tX}^2
$$
and exact endpoints \(y(0)=y_0,\ y(T)=0\). The continuous problem and each finite sample-and-hold and impulse problem have unique optimizers. The latter controls are compared after the source reconstruction that divides an impulse by the cell length and takes the first cell to be zero. The three optimizers satisfy
$$
u_h\longrightarrow u_* \text{ in } L^2_tX,\qquad
y_h\longrightarrow y_* \text{ in } L^\infty_tX,\qquad
J_h^*\longrightarrow J^* \tag{3}
$$
as the original uniform mesh tends to zero.

**Uniform approximation of the physical trajectory.** For a step control with values \(u_j\), let \(D_hu(t)\) be the impulse state contribution with jumps \(h u_j\) at \(jh\) (the \(j=0\) value is zero). Let \(Du(t)=\int_0^t S(t-s)u(s)ds\). Then
$$
\sup_{0\le t\le T}\|D_hu(t)-Du(t)\|\le C\sqrt h\,\|u\|_{L^2_tX} \tag{4}
$$
with the customary left or right values at the jumps. Applied to the one-sided heat kernel, this is the cell estimate of #27264 §2. Explicitly, the cell containing \(t\) and its preceding cell each give coefficient error at most \(2h\). For a cell whose left endpoint is \(\ell\ge2\) mesh steps before the current cell, the coefficient difference is bounded by \(Ch/(\ell-1)\) using \(\|LS(r)\|\le C/r\). Future cells have zero coefficient. Cauchy–Schwarz against \(h\sum_j\|u_j\|^2\) proves (4). The continuous part \(S(t)y_0\) is exactly shared.

**Feasibility and recovery with the exact terminal state.** For a sampled control held at the same value on all cells the final forcing operator is \(Q(T)\). For impulses held at the same reconstructed value on all allowed cells it is
$$
Q_h(L)=h\sum_{j=1}^{n-1}S(T-jh),\qquad h=T/n.
$$
For each \(\lambda>0\),
$$
Q_h(\lambda)\ge(T-h)e^{-T\lambda}.
$$
The constant controls \(-Q(T)^{-1}S(T)y_0\) and \(-Q_h(L)^{-1}S(T)y_0\) are therefore defined by bounded spectral multipliers, of norm at most \(1/T\) and \(1/(T-h)\), respectively. They give feasible controls for every initial state. The feasible affine sets are closed, and the control norm gives strict convexity and coercivity.

For the recovery of an arbitrary exact continuous pair, let \(P_m\) be the projection onto the first \(m\) Dirichlet modes. On \(P_mX\), approximate \(P_mu_*\) by its cell averages, omitting the first cell in the impulse scheme. For fixed \(m\) these controls converge in \(L^2_tX\) to \(P_mu_*\). Their terminal error from initial state \(P_my_0\) tends to zero by continuity of \(D\), and by (4) in the impulse case. Correct that error exactly by a constant control in \(P_mX\) on all allowed cells, using \(Q(T)^{-1}\) or \(Q_h(L)^{-1}\) restricted to \(P_mX\). The inverses on this fixed subspace are uniformly bounded for \(h\le T/2\) by the displayed spectral lower bound. The correction thus tends to zero. On the complementary modes use the same feasible spectral multipliers with initial datum \((I-P_m)y_0\). Their \(L^2_tX\) norm is at most \(C_T\|(I-P_m)y_0\|_X\). Letting \(m\to\infty\) and taking a diagonal sequence gives feasible reconstructed controls converging to \(u_*\), and (4) and boundedness of \(D:L^2_tX\to L^\infty_tX\) give convergence of their actual states. This proves the upper bound on the minima with no relaxed error at \(T\).

The minimizers are uniformly bounded in \(L^2_tX\) by comparison with the uniformly bounded constant controls above. Every weak cluster point is continuously feasible by (4) at \(t=T\) and boundedness of \(D(T)\). Weak lower semicontinuity of the continuous cost and (4) give the reverse inequality on the minima. Uniqueness gives the same weak limit \(u_*\) for all subsequences. The weak convergence and convergence of squared norms of the pairs \((u_h,S(\cdot)y_0+Du_h-y_d)\) in \(L^2_tX\oplus L^2_tX\) give strong convergence of the controls. The asserted state and cost limits follow.

## 3. Exact scope of the precedents

Qin–Wang's Theorem 1.3 already rules out the localized finite-impulse branch when the complement contains an open set. Its mechanism uses a last-jump spatial unique continuation argument. For sample-and-hold the last-interval input is \(Q(s)f\); the positive-time analytic quantity in (1) is the held forcing recovered after applying the generator, rather than a jump at the endpoint. [Qin–Wang, 1701.05717 Theorem 1.3](https://arxiv.org/pdf/1701.05717#page=3).

Liu–Lin–Wang's Remark 2.2 gives one held interval and constructs some initial data for which approximate null control at that interval's endpoint fails. That argument does not imply the zero null-controllable subspace for an arbitrary number of cells, since previous controls can change the initial datum of the last cell. Wang–Yang–Zhang's sampled-data approximation has a strictly positive target radius, and their finite sampling-grid theorem controls the error with a positive tolerance. Lü–Zuazua's piecewise-constant exact controls use infinitely many pieces accumulating at \(T\). The fixed-terminal obstruction above concerns the exact target and all finite partitions, including the source mesh. [Liu–Lin–Wang, 1807.01220 Remark 2.2](https://arxiv.org/pdf/1807.01220#page=7), [Wang–Yang–Zhang, 1701.06116 §§1–2](https://arxiv.org/pdf/1701.06116#page=9), [Lü–Zuazua, Theorem 1.1](https://verso.mat.uam.es/web/ezuazua/documentos_public/archivos/publicaciones/03Zuazua_accepted_14.pdf#page=4).
