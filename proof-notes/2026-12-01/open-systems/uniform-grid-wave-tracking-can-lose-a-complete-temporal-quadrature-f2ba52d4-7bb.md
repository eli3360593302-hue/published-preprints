# Uniform-grid wave tracking can lose a complete temporal quadrature

[Research question card](../../../problems/open-systems/uniform-grid-wave-tracking-can-lose-a-complete-temporal-quadrature-f2ba52d4-7bb.md)

## Original problem

Does the original uniform-grid impulse approximation of the periodic quadratic heat tracking problem extend to the internally controlled Dirichlet wave equation under the geometric control condition emphasized by the authors?

Replace the first equation of (1.2) by y_tt=Delta y+chi_omega u, same quadratic displacement tracking, same prescribed grid times and periodic displacement, or both displacement and velocity for the natural energy model. Distributed interior actuator under continuous GCC, exact physical evolution.

[Trélat–Wang–Zhang 15M1040670 §1.4 More general evolution equations, pp.2794–2795; arXiv:1509.05932v1 PDF p.8, paragraph starting The case of hyperbolic equations.](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=8)

## Result

The wave analogue of the original uniform-grid impulse and sample-and-hold periodic optimal tracking estimates is false, even on an interval with a proper distributed control set satisfying the continuous geometric control condition. For every fixed irrational $T/(2\pi)>1$, a sequence of unit-norm tracking references and finer uniform meshes has state and optimal-value differences bounded below. At $T=2\pi\sqrt2$ the control error is also bounded below. The witness works both with periodic displacement alone and with the periodic displacement and velocity required for the usual wave energy state.

## Proof and verification

**Scope.** The wave analogue of the original uniform-grid impulse and sample-and-hold periodic optimal tracking estimates is false, even on an interval with a proper distributed control set satisfying the continuous geometric control condition. For every fixed irrational \(T/(2\pi)>1\), a sequence of unit-norm tracking references and finer uniform meshes has state and optimal-value differences bounded below. At \(T=2\pi\sqrt2\) the control error is also bounded below. The witness works both with periodic displacement alone and with the periodic displacement and velocity required for the usual wave energy state.

**Source.** Trélat–Wang–Zhang [SICON 54(5), §1.4, “More general evolution equations,” pp. 2794–2795](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=8), proposes replacing the heat dynamics in (1.2) by the controlled wave equation and asks what becomes of the corresponding impulse approximation. It specifically invokes continuous exact controllability under the geometric control condition. The cost, uniform grid and reconstruction are those of their periodic tracking problem. [arXiv:1509.05932v1, PDF p. 8](https://arxiv.org/pdf/1509.05932v1#page=8).

## 1. The lost tracking direction

Take \(\Omega=(0,\pi)\), any fixed nonempty proper open control subinterval \(\omega\subset\Omega\), and \(T=2\pi\alpha\) with \(\alpha>1\) irrational. The speed-one reflected rays meet \(\omega\) within a full round trip of length \(2\pi\), so this setup meets the continuous geometric control condition. Set \(L=-\partial_x^2\) with Dirichlet endpoints and \(\phi_q(x)=\sqrt{2/\pi}\sin(qx)\). Use the literal acceleration control in
$$
y_{tt}+Ly=\mathbf1_\omega u,\qquad y|_{\partial\Omega}=0,
$$
and the original quadratic displacement cost \(\frac12\|y-y_d\|_{L^2_{t,x}}^2+\frac12\|u\|_{L^2_{t,x}}^2\). Impulses enter the equation as \(\mathbf1_\omega\sum_{j=1}^{n-1}v_j(x)\delta_{jT/n}\); the original cost on impulse amplitudes is \(\frac{1}{2h}\sum_j\|v_j\|^2\). A true impulse leaves displacement continuous and jumps velocity.

Choose integer \(p,q>0\) and write \(\kappa=p/\alpha\), \(d=q^2-\kappa^2\), \(s_p(t)=\sqrt{2/T}\sin(\kappa t)\), \(\psi=s_p\phi_q\). This test has period \(T\) and norm 1. Set the number of cells to \(n=p\). Test the actual impulsive PDE against \(\psi\):
$$
d\,\langle y,\psi\rangle
=\sum_{j=1}^{p-1}s_p(jT/p)
    \langle\mathbf1_\omega v_j,\phi_q\rangle=0. \tag{1}
$$
This identity follows by integration by parts on the cells, including the true velocity jumps. The endpoint terms vanish even under the literal return \(y(T)=y(0)\) with no condition on velocity, since \(\psi(T)=\psi(0)=0\) and \(\psi_t(T)=\psi_t(0)\). For held controls (1) holds with the right side replaced by the sum of their cell amplitudes paired with the cell integrals of \(s_p\). Those integrals are also all zero. Irrationality gives \(d\ne0\), so the output of either finite approximation has exactly zero component along \(\psi\), for any admissible magnitudes or shapes of the controls.

For target \(y_d=\psi\) the tracking term is \(\frac12(1+\|y\|^2)\) for every such discrete trajectory. The unique discrete optimum therefore has zero state and zero control, with cost \(1/2\). This conclusion requires no stability or solvability assertion for the periodic problem with arbitrary imposed impulses, since the zero pair is feasible and already minimizes over all physically feasible pairs.

## 2. The same direction is accessible at bounded cost continuously

Choose infinitely many \(p,q\to\infty\) with \(|\alpha-p/q|<q^{-2}\), using ordinary continued fraction convergents. The detuning \(d\) stays bounded, since
$$
|d|=\frac{|\alpha q-p|\,|\alpha q+p|}{\alpha^2}.
$$
Let \(m_q^2=\|\mathbf1_\omega\phi_q\|_X^2=|\omega|/\pi+O_\omega(q^{-1})\) and \(g_q=\mathbf1_\omega\phi_q/m_q^2\), so \(\langle g_q,\phi_q\rangle=1\) and \(\|g_q\|\) is bounded. A legitimate continuous test pair is
$$
\widetilde u=s_p\,d g_q,\qquad
\widetilde y=s_p\,d(L-\kappa^2)^{-1}g_q .
$$
It satisfies the PDE with the proper localized control and the strong full energy return. For each \(p,q\) the resolvent exists, since no spatial integer mode equals \(p/\alpha\). Its component along \(\phi_q\), after multiplication by \(d\), is exactly 1. On its orthogonal complement the smallest eigenvalue distance to \(\kappa^2\) is at least \(2q-1-|d|\) for large \(q\). Hence \(\langle\widetilde y,\psi\rangle=1\), \(\|\widetilde y\|\le 1+O_\omega(1/q)\) and \(\|\widetilde u\|\le C_{\alpha,\omega}\).

Testing with the best scalar multiple of this pair gives
$$
J_{\rm cont}^*\le \frac12-
\frac{1}{2(\|\widetilde y\|^2+\|\widetilde u\|^2)}
\le\frac12-c_{\alpha,\omega} \tag{2}
$$
uniformly along the chosen meshes. This estimate applies to either reading of the endpoint condition. Any continuous permissible minimizer, or any pair with cost near the infimum, has \(\langle y,\psi\rangle\ge c_{\alpha,\omega}/2\) for sufficiently accurate minimization, by expanding the quadratic cost. Therefore both the optimal-value and displacement differences stay bounded below, despite \(h=T/p\to0\). The lower bound on displacement is already in the original volume \(L^2\) norm and hence also rules out the analogous estimates in every \(L^r_tL^2_x\) with \(2\le r\le\infty\).

With the natural full energy periodic return a continuous minimizer exists directly for these targets. The time projection onto the real sine at frequency \(\kappa\) commutes with the distributional periodic equation and with the fixed spatial actuator, and can only lower the quadratic cost. The projected problem has state \(s_p(L-\kappa^2)^{-1}\mathbf1_\omega f\) from any \(f\in X\), and is a bounded coercive Hilbert minimization. Its minimizer is a genuine strong periodic energy state and is optimal against every admissible continuous pair. For the literal displacement-only return, (2) already bounds the infimum, and the lower bound on the difference holds for any minimizing sequence.

For an explicit fixed period, take \(\alpha=\sqrt2\) and \(p+q\sqrt2=(3+2\sqrt2)^k\), so \(d=-1/2\) exactly. Testing the continuous PDE on \(\psi\) gives \(d\langle y,\psi\rangle=\langle u,\mathbf1_\omega\psi\rangle\) with either endpoint convention. Thus a continuous optimal or near-optimal control has \(L^2\) norm bounded below on this sequence. The impulse reconstruction gives zero and the held optimum is zero. All three uniform comparisons then fail at fixed control interval and period.

## 3. Related fixed-endpoint control observation

For the distinct task of exact endpoint reachability across arbitrary fixed finite times, velocity impulses on the whole interval also fail to give surjectivity onto the energy space. In spatial mode \(q\), the normalized energy coordinates \((q y_q,\dot y_q)\) receive from the \(j\)-th impulse the column \((\sin(q(T-\tau_j)),\cos(q(T-\tau_j)))\) times the corresponding impulse coefficient. Pigeonhole simultaneous approximation, applied to \((\tau_j-\tau_1)/\pi\), gives arbitrarily large integers \(q\) for which all columns approach the same line. In each such mode a unit output orthogonal to the first column has adjoint endpoint norm tending to zero. A bounded onto endpoint map would have adjoint bounded below, by the open mapping theorem. This observation is valid for the standard velocity-jump port here; the periodic optimization counterexample above does not require any statement about its endpoint controllability. A conditional controllability theorem for a different impulse mechanism or a varying choice of times is compatible with (1)–(2).

## 4. Prior work and reusable step

Khapalov's paper cited by the source studies exact control of hyperbolic endpoint states using suitable impulse controls and a Huygens-type property. That does not give the periodic optimal tracking approximation for a prescribed uniform mesh. The later continuous periodic turnpike analysis of Trélat–Zhang–Zuazua treats continuous inputs and illustrates a wave velocity-tracking problem. Standard time-discrete wave observability analyzes a discretized state PDE rather than the exact wave with the prescribed physical impulses. The same temporal cell-average cancellation used in #27273 §5 applies here to the sinusoidal test. The new dynamical step is the exact weak wave identity (1) and the bounded continuous spatial detuning return (2). [Khapalov, 10.1080/00036819608840505](https://doi.org/10.1080/00036819608840505), [Trélat–Zhang–Zuazua, 1610.01912 §2.2](https://arxiv.org/pdf/1610.01912#page=10), [Zhang–Zheng–Zuazua, time-discrete waves](https://www.aimsciences.org/article/doi/10.3934/dcds.2009.23.571).
