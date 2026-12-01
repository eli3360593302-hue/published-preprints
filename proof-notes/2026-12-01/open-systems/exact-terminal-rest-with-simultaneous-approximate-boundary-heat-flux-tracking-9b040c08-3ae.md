# Exact terminal rest with simultaneous approximate boundary heat flux tracking

[Research question card](../../../problems/open-systems/exact-terminal-rest-with-simultaneous-approximate-boundary-heat-flux-tracking-9b040c08-3ae.md)

## Original problem

Can the same Dirichlet boundary control drive the actual heat state exactly to rest at T and approximate an arbitrary prescribed L2 trajectory of the outward normal flux on the separate observed boundary patch over the full prescribed tracking interval?

Every bounded smooth connected domain, both nonempty relatively open control and observation patches disjoint; every T>0. Natural L2 time-boundary control and flux target, zero initial state for the main result and any initial state with L2 free observed flux; arbitrary L2 initial state on a positive-start observation window. Exact terminal state in the Dirichlet transposition trace, no post-T cleanup.

[Bárcena-Petisco–Zuazua 10.1109/TAC.2024.3476174 §V Simultaneous tracking and null control; arXiv:2310.00314v3 p.6 lines 904–907; model (1),(2),(16) and approximate convention in Proposition II.1](https://arxiv.org/pdf/2310.00314v3#page=6)

## Result

Every bounded connected $C^1$ Euclidean domain and finite $T>0$, with the original Dirichlet actuator on any nonempty relatively open control patch and flux target on a separated observation patch. One control in $L^2$ on that patch and over $(0,T)$ imposes the terminal state exactly and approximates every $L^2$ flux target. The theorem allows arbitrary initial $L^2$ data when the observation starts at positive time, and allows time zero whenever the initial state's free observed flux is in $L^2$, including the source's zero initial state.

## Proof and verification

**Scope.** Every bounded connected \(C^1\) Euclidean domain and finite \(T>0\), with the original Dirichlet actuator on any nonempty relatively open control patch and flux target on a separated observation patch. One control in \(L^2\) on that patch and over \((0,T)\) imposes the terminal state exactly and approximates every \(L^2\) flux target. The theorem allows arbitrary initial \(L^2\) data when the observation starts at positive time, and allows time zero whenever the initial state's free observed flux is in \(L^2\), including the source's zero initial state.

**Original question.** Bárcena-Petisco–Zuazua, §V, “Simultaneous tracking and null control.” Equations (1), (2), and (16) prescribe the genuine Dirichlet heat input and separated normal flux. Proposition II.4 specifies the original \(L^2\) approximate tracking convention, with arbitrary accuracy. We keep the terminal null condition exact. [Original §V](https://arxiv.org/pdf/2310.00314v3#page=6), [original Proposition II.4 and Eq. (16)](https://arxiv.org/pdf/2310.00314v3#page=3).

## 1. Statement and operators

Let \(\Gamma\subset\partial\Omega\) be relatively open and nonempty, and let \(\Sigma\) be the flux patch of Proposition II.4. It suffices to use a smaller nonempty relatively open \(\Gamma_0\) compactly contained in \(\Gamma\) and at positive distance from \(\overline\Sigma\). This also handles disjoint relatively open patches with touching closures. Let \(U=L^2((0,T)\times\Gamma_0)\), \(F=L^2((0,T)\times\Sigma)\). With \(0\le\tau<T\), the target can instead be specified in \(F_\tau=L^2((\tau,T)\times\Sigma)\).

For \(v\in U\), let \(y_v\) be the heat transposition solution with zero initial state and lateral Dirichlet data \(v\mathbf1_{\Gamma_0}\). Define

$$
Mv=y_v(T)\in H^{-1}(\Omega),\qquad
Kv=\partial_\nu y_v\big|_{(0,T)\times\Sigma}\in F .
$$

We prove

$$
\overline{K(\ker M)}=F. \tag{1}
$$

The closed kernel imposes actual rest, since the terminal trace represents the state in the continuous Dirichlet extrapolation \(H^{-1}\) and zero there is the zero distribution. With the actuator set to zero after \(T\), this terminal state stays identically zero. The proof of (1) never adds control after \(T\) or replaces \(Mv=0\) by a tolerance.

We first give exact details for the operators on the original boundary regularity. Let \(A=-\Delta_D\) be the positive self-adjoint Dirichlet Laplacian in \(X=L^2(\Omega)\), so \(D(A)=\{\phi\in H_0^1(\Omega):\Delta\phi\in L^2(\Omega)\}\), and let \(S(t)=e^{-tA}\). The Rellich–Nečas trace bound on a Lipschitz domain is \(\|\partial_\nu\phi\|_{L^2(\partial\Omega)}\le C\|\phi\|_{D(A)}\). Zero-boundary inhomogeneous heat has \(L^2_tD(A)\) regularity for \(L^2_{t,x}\) forcing and zero initial data by the scalar spectral estimate, so transposition gives a bounded map from \(L^2\) Dirichlet input to \(L^2_{t,x}\) state. The same trace bound shows that \(M\) is bounded to \(H^{-1}\). Indeed, for \(\phi\in H_0^1=D(A^{1/2})\),

$$
\langle Mv,\phi\rangle=-\int_0^T\!\!\int_{\Gamma_0}
v\,\partial_\nu S(T-t)\phi,\qquad
\int_0^T\|A S(s)\phi\|^2ds\le\tfrac12\|A^{1/2}\phi\|^2 .
\tag{2}
$$

The graph norm can be replaced by \(\|A\phi\|\) by the positive Dirichlet gap. The analogous terminal map for any intermediate time is uniformly bounded on \(L^2\) inputs by the same calculation. These endpoints are continuous in time in \(H^{-1}\) by density of smooth controls and the uniform estimate. Their values agree with the physical transposition trajectory by (2) or the weak equation. [Ancona, Rellich formula and normal trace on the operator domain](https://doi.org/10.5565/PUBLMAT_42198_12).

Off the support of the Dirichlet input, a spatial cutoff times the zero-initial state has \(L^2_tD(A)\) regularity. For the estimate, start with smooth compatible boundary approximations. Local heat energy with a squared spatial cutoff, supported where the boundary data vanish, bounds \(\nabla y\) in \(L^2\) on a smaller such region by the global \(L^2_{t,x}\) norm of \(y\), at zero initial state. A second spatial cutoff \(\chi\) gives a zero-boundary equation with forcing \(-2\nabla\chi\cdot\nabla y-(\Delta\chi)y\in L^2\) and zero initial state. Maximal regularity and the graph trace bound then give the asserted \(L^2\) flux bound, which passes to all \(L^2\) data by transposition. Applying this near \(\Sigma\) proves boundedness of \(K\), and applying the time-reversed argument to boundary data on \(\Sigma\) gives the corresponding actual trace on \(\Gamma_0\).

## 2. Closing the terminal adjoint traces before the deadline time

Fix \(f\in F\) orthogonal to \(K(\ker M)\). The original sidewise adjoint is \(q_f\), the backward heat solution with terminal zero and boundary Dirichlet data \(f\mathbf1_\Sigma\):

$$
-\partial_t q_f-\Delta q_f=0,\qquad
q_f|_{\partial\Omega}=f\mathbf1_\Sigma,\qquad q_f(T)=0 .
$$

Green's identity gives \(K^*f=\partial_\nu q_f|_{\Gamma_0}\). The sign follows by integrating \((\partial_t-\Delta)y_v\) against \(q_f\), with \(y_v(0)=0\) and \(q_f(T)=0\). The identity holds for general \(L^2\) data by approximation, using the separated-patch trace bounds above on both sides.

By (2), the orthogonal complement of \(\ker M\) equals the \(U\)-closure of all homogeneous backward adjoint traces, with terminal data in \(H_0^1\). There is thus a sequence \(\phi_n\in H_0^1(\Omega)\) such that for \(p_n(t)=S(T-t)\phi_n\),

$$
\partial_\nu p_n|_{\Gamma_0}\longrightarrow
\partial_\nu q_f|_{\Gamma_0}\quad\text{in }U. \tag{3}
$$

The sign in (2) has been absorbed in \(\phi_n\). One cannot assume \(\phi_n\) is bounded. To obtain the closedness needed here, fix \(0<b<c<T\) and apply homogeneous boundary observability only on \((b,c)\):

$$
\|(p_n-p_m)(b)\|_X
\le C_{b,c,\Gamma_0}
\|\partial_\nu(p_n-p_m)\|_{L^2((b,c)\times\Gamma_0)}. \tag{4}
$$

This is the exact classical final-state observability estimate under time reversal, for the actual normal derivative. It applies to bounded connected \(C^1\) domains. More precisely, these domains satisfy the locally star-shaped condition by Remark 6 and Theorem 8 of Apraiz–Escauriaza–Wang–Zhang. Their Theorem 3 gives (1.4), and the proof of Remark 13 gives the boundary \(L^2\) inequality (6.11) on the last half of a forward observation interval, which implies the displayed full-interval version. One may shorten to intervals of length at most one when necessary. The one-dimensional interval case uses the same classical boundary observability or its sine-series version. [Apraiz–Escauriaza–Wang–Zhang, Remark 6 and Theorem 8](https://arxiv.org/pdf/1202.4876v4#page=10), [proof of Remark 13, Eq. (6.11)](https://arxiv.org/pdf/1202.4876v4#page=36).

Equations (3)–(4) show that \(p_n(b)\) is Cauchy in \(X\) for each \(b<T\). For \(t\le b\), \(p_n(t)=S(b-t)p_n(b)\). After moving to any smaller time interval separated from \(b\), semigroup smoothing makes this convergence locally uniform in \(D(A)\) and in all fixed orders of time derivatives. Limits obtained with different \(b\) agree by the same identity. Consequently a genuine backward homogeneous Dirichlet solution \(p\) exists locally throughout \(0<t<T\), and, by the graph trace bound and (3), satisfies

$$
\partial_\nu p|_{\Gamma_0}=\partial_\nu q_f|_{\Gamma_0}.
\tag{5}
$$

This construction uses convergence only away from the possibly singular terminal endpoint of the adjoint sequence. It preserves the common physical boundary trace over the entire open time interval.

## 3. The observable boundary datum must vanish

Near \(\Gamma_0\), the difference \(q_f-p\) satisfies homogeneous backward heat and has zero Dirichlet and normal traces. The off-diagonal graph regularity established in §1 ensures that these are the weak Green traces of the same state. Extend the difference by zero through a small part of \(\Gamma_0\). Both zero traces make the extension solve the heat equation distributionally across the patch. It therefore vanishes on a neighboring interior open cylinder, by spatial analyticity of interior homogeneous heat solutions, and then in the connected domain on each time slice. In detail, the local argument works on any compact time interval in \((0,T)\); the extension is homogeneous on a neighborhood of the patch, and the spatial analytic continuation has no interior sources. Thus \(q_f=p\) throughout \((0,T)\times\Omega\). This is the original boundary continuation mechanism in the proof of Proposition II.4, now applied after (4).

To recover the lateral datum even on a \(C^1\) boundary, insert any smooth time-compact function times any \(\psi\in D(A)\) as the test function in the transposition identity for \(q_f\). For \(p\) the same identity has zero lateral term. Equality in the interior then gives \(\int_{\partial\Omega} f(t)\mathbf1_\Sigma\,\partial_\nu\psi=0\) distributionally in time. The normal traces of \(D(A)\) are dense in \(L^2(\partial\Omega)\): their annihilator is the kernel of the elliptic \(L^2\) Dirichlet Poisson lifting, by \((H_g,A\psi)=-\int_{\partial\Omega}g\,\partial_\nu\psi\), and that lifting is injective. This argument applies to Lipschitz domains, hence to the present \(C^1\) domain. For an interval the two endpoint derivatives of smooth test functions with zero endpoint values are freely specified. Therefore \(f=0\), proving (1). [Elliptic Dirichlet lifting and injectivity, arXiv:1803.07550, §1 and Corollary 4.8](https://arxiv.org/pdf/1803.07550#page=24).

For nonzero initial data \(y_0\in X\), the same homogeneous observability inequality gives a boundary control \(v_0\in U\) with \(Mv_0=-S(T)y_0\). For example, the functional \(\langle S(T)y_0,\phi\rangle\) is bounded by \(C\|y_0\|\|M^*\phi\|_U\) on \(H_0^1\) by (4) on the full interval, and Riesz representation gives this control. Let its physical observed trajectory, including the free part, be \(w_0\). In the whole-interval case \(w_0\in F\) whenever the free trace is in \(F\); this holds in particular for \(y_0\in H_0^1\) by (2). For arbitrary \(y_0\in X\) and \(\tau>0\), semigroup smoothing gives \(w_0\in F_\tau\). The restriction of a dense subset of \(F\) to \((\tau,T)\times\Sigma\) is dense in \(F_\tau\). Use (1) to approximate \(w-w_0\) by the observation of a control in \(\ker M\), and add this control to \(v_0\). The terminal state remains exactly zero.

## 4. Scope and antecedents

The exact terminal requirement pays the closure step (3)–(4), which is absent from ordinary approximate tracking or ordinary null controllability separately. Neither the finite-speed wave theorem cited by the source nor the exact one-dimensional Gevrey tracking range identifies the same simultaneous \(L^2\) closure. This result addresses tracking with arbitrary \(L^2\) accuracy. Arbitrary \(L^2\) profiles cannot be tracked exactly even without the terminal constraint, as already noted in source Remark II.5. In the special one-dimensional setup, the source's flatness series (25) also gives exact simultaneous tracking and nullity for every Gevrey-order-\(<2\) profile flat at both endpoints, since every state coefficient vanishes at \(T\). [Original Eq. (25) and Remark II.5](https://arxiv.org/pdf/2310.00314v3#page=4), [Davron–Lissy](https://arxiv.org/abs/2511.07326).
