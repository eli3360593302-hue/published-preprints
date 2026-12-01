# First-order sharp state error for periodic optimal heat impulses

[Research question card](../../../problems/open-systems/first-order-sharp-state-error-for-periodic-optimal-heat-impulses-597e0dbd-c02.md)

## Original problem

Determine whether the rate h^(1/2) is sharp for the actual optimal-state L-infinity error with full spatial actuator, and whether the same rate holds for proper actuator, as conjectured together in Remark 4 under the original periodic model.

Original bounded smooth domain, Dirichlet heat, fixed actuator indicator (with admissible proper open subset or full actuator), arbitrary L2 reference, original impulse time mesh and first cell omission, actual piecewise heat state, estimates uniform over reference and mesh.

[Trélat–Wang–Zhang 15M1040670 §1.3 Remark 4 immediately after Theorem 2 and footnote 1; arXiv:1509.05932v1 p.6, lines 620–626](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=6)

## Result

First-order sharp state error for periodic optimal heat impulses.

The original Dirichlet heat equation on a bounded smooth domain, fixed full or localized internal actuator, arbitrary $L^2$ periodic tracking reference, original uniform impulse times and first-cell omission. The result in fact holds for any fixed bounded control operator into the heat state space. The lower bound uses a single fixed reference for each nonzero actuator.

## Proof and verification

**Scope.** The original Dirichlet heat equation on a bounded smooth domain, fixed full or localized internal actuator, arbitrary \(L^2\) periodic tracking reference, original uniform impulse times and first-cell omission. The result in fact holds for any fixed bounded control operator into the heat state space. The lower bound uses a single fixed reference for each nonzero actuator.

**Original conjecture.** Remark 4 after Theorem 2 of Trélat–Wang–Zhang conjectures that the \(h^{1/2}\) uniform-in-time state estimate is sharp for \(\omega=\Omega\), and that \(h^{1/2}\) also holds for proper \(\omega\). Its footnote refers to sharp results for two auxiliary estimates, not the comparison of the actual optimal states. We obtain the sharp exponent \(1\) for the optimal states in both cases. [Original §1.3, Remark 4 and footnote 1](https://arxiv.org/pdf/1509.05932v1#page=6).

Let \(A=-\Delta_D\) be positive on \(X=L^2(\Omega)\) and \(B:V\to X\) be bounded, with \(B=\chi_\omega\) in the original model. Write \((y_*,u_*)\) and \((y_{I,h},g_h)\) for the continuous and genuine impulse optima for the source objective

$$
\tfrac12\|y-r\|_{L^2_tX}^2+\tfrac12\|u\|_{L^2_tV}^2 .
$$

The continuous state is \(y'+Ay=Bu\), with \(y(0)=y(T)\). The impulse state has \(y'+Ay=0\) inside each cell, the jump is \(hBg_j\) at \(jh\) for \(1\le j<n\), and \(g_h|_{[jh,(j+1)h)}=g_j\), \(g_0=0\), \(h=T/n\). Exact periodicity is retained. Then

$$
\|y_{I,h}-y_*\|_{L^\infty_tX}\le Ch\|r\|_{L^2_tX}. \tag{1}
$$

For any \(B\ne0\), some admissible time-independent \(r\ne0\) gives

$$
\|y_{I,h}-y_*\|_{L^p_tX}\ge c_p h
\qquad(1\le p\le\infty)
\tag{2}
$$

for all sufficiently small \(h\). Thus the uniform error in every such state norm is first order. The identical reference also has control error of at least order \(h^{1/2}\).

## 1. A comparison of the two actual controls on active cells

In this proof time-space \(L^2\) inner products use \(dt/T\); fixed-period constants convert the estimates to unnormalized norms. Let \(S(t)=e^{-tA}\) and set \(K(s)=S(s)(I-S(T))^{-1}\) for \(0\le s<T\). Define

$$
Gu(t)=\int_0^T K((t-s)\bmod T)Bu(s)\,ds,\qquad
I_h g(t)=h\sum_{k=0}^{n-1}K((t-kh)\bmod T)Bg_k .
$$

These give the actual periodic state under a distributed driver and periodic atoms, respectively, taking the right value at each atom. The impulse optimum uses the closed step subspace \(\mathcal E_h^0\) with \(g_0=0\). In intermediate estimates we also use \(I_h\) on all steps. The spectral gap makes \(K\) bounded, so \(G:L^1_tV\to L^\infty_tX\) and \(I_h:\mathcal E_h\subset L^2_tV\to L^\infty_t X\) are uniformly bounded by integration and discrete Cauchy–Schwarz. Write \(P_h\) and \(P_h^0\) for the orthogonal projections onto all steps and steps with \(g_0=0\). In particular \(P_h^0\) is ordinary cell averaging with the first average then set to zero.

On step controls we also have

$$
\|I_hg-Gg\|_{L^2_tX}\le Ch\|g\|_{L^2_tV}. \tag{3}
$$

For a self-contained check, let \(\nu_\ell=2\pi\ell/T\), \(q_\ell=n^{-1}\sum_k g_ke^{-2\pi i\ell k/n}\), and \(m_\ell=(1-e^{-i\nu_\ell h})/(i\nu_\ell h)\) with \(m_0=1\). The \(\ell\)-th state difference coefficient is \((i\nu_\ell+A)^{-1}B(1-m_\ell)q_\ell\). In each residue class \(\ell=\rho+kn\) choose \(|\rho|\le n/2\). For \(k=0\), \(|1-m_\rho|\le C|\rho|/n\) and the resolvent is \(O((1+|\rho|)^{-1})\). For \(k\ne0\) the factor has norm at most \(C/(n|k|)\). Sum the squares and use the finite Parseval identity \(\sum_\rho\|q_\rho\|^2=\|g\|_2^2\). This is the same alias comparison as #27288, Eq. (5), with the original heat resolvent also valid at zero.

The continuous normal equation is \((I+G^*G)u_*=G^*r\). In time Fourier variables \(\|G_\ell\|\le C/(1+|\ell|)\); since \((I+G_\ell^*G_\ell)^{-1}\) has norm at most \(1\), the equation gives

$$
\|u_*\|_{H^1_{\mathrm{per}}(0,T;V)}\le C\|r\|_2.
$$

For comparison, let \(\bar g_h\) be the optimizer for the restricted step space \(\mathcal E_h^0\) under the distributed state map \(G\). Projecting its normal equation and subtracting the one for \(u_*\) gives

$$
\bigl(I+P_h^0G^*G|_{\mathcal E_h^0}\bigr)(\bar g_h-P_h^0u_*)
=P_h^0G^*G(u_*-P_h^0u_*).
$$

The inverse on the left is a contraction. Cell-average error in \(L^1\) is at most \(Ch\|u_*'\|_{L^1}\) on the active cells. The omitted first cell costs at most \(h\|u_*\|_\infty\) in \(L^1\). Thus \(\|u_*-P_h^0u_*\|_{L^1}\le Ch\|r\|_2\). The mapping \(G:L^1\to L^\infty\) bounds the right side by \(Ch\|r\|_2\). This gives \(\|\bar g_h-P_h^0u_*\|_2\le Ch\|r\|_2\).

Both \(g_h\) and \(\bar g_h\) have norm at most \(\|r\|_2\) by using the zero trial in their own cost. On their common closed step space the \(I_h\) and \(G\) normal gradients differ at \(\bar g_h\) by at most \(Ch\|r\|_2\) by (3). The \(I_h\) Hessian there is \(I+(I_h|_{\mathcal E_h^0})^*I_h|_{\mathcal E_h^0}\ge I\). Subtract the two equations on the step space to obtain

$$
\|g_h-P_h^0u_*\|_2\le Ch\|r\|_2. \tag{4}
$$

This comparison uses the \(L^1\) state effect of the missing cell, although the reconstructed control has only a square-root \(L^2\) error on that cell.

## 2. Uniform first-order comparison on the projected optimal input

Let \(v\in H^1_{\mathrm{per}}(0,T;V)\) and \(g=P_h v\). We show

$$
\|(I_h-G)P_hv\|_{L^\infty_tX}\le Ch\|v\|_{H^1}. \tag{5}
$$

Fix \(t=jh+\delta\), \(0\le\delta<h\), and first consider the control whose value in every cell is \(g_j\). On any spectral value \(\lambda>0\) of \(A\), the difference multiplier into the state, after \(B\), is

$$
\frac{h e^{-\delta\lambda}}{1-e^{-h\lambda}}-\frac1\lambda
=h\left(\frac{e^{-\theta x}}{1-e^{-x}}-\frac1x\right),
\qquad x=h\lambda>0,\quad\theta=\delta/h.
$$

The parenthesis belongs to \([-1,1]\), since
\(x^{-1}\le(1-e^{-x})^{-1}\le 1+x^{-1}\), and \(e^{-\theta x}(1-e^{-x})^{-1}\) lies between \((1-e^{-x})^{-1}-1\) and \((1-e^{-x})^{-1}\). The spectral theorem gives a uniform \(h\|B g_j\|\) bound for this portion. No commutation of \(B\) with the heat operator is needed.

The residual step control has values \(g_k-g_j\). Its current-cell value is zero. For the cell \(k=j-m\bmod n\) with \(m\ge1\), subtracting the ordinary cell kernel integral from its atom kernel gives an operator weight of norm at most \(Ch/m\). At \(m=1\) this follows from boundedness of \(K\). For \(m\ge2\) the full lag interval belongs to \([(m-1)h,T)\), and \(\|K'(s)\|\le C/s\) bounds the weight by \(Ch/(m-1)\). Periodic absolute continuity and Cauchy–Schwarz give

$$
\|g_{j-m}-g_j\|
\le \frac1h\int_0^h\|v(jh+\tau-mh)-v(jh+\tau)\|\,d\tau
\le \sqrt{mh}\,\|v'\|_{L^2(0,T;V)} .
$$

Indeed the integrand compares values along one backward arc of length \(mh\le T\). Consequently the residual state norm at \(t\) is bounded by

$$
C h\sqrt h\,\|v'\|_{L^2}\sum_{m=1}^{n-1} m^{-1/2}
\le Ch\|v'\|_{L^2}.
$$

Together with \(\|g_j\|\le\|v\|_\infty\) this proves (5). Removing the first atom changes \(I_hP_h v\) in uniform norm by at most \(Ch\|v\|_\infty\) directly from \(K\). Ordinary projection has \(L^1\) error \(Ch\|v'\|_{L^1}\), so

$$
\|I_hP_h^0v-Gv\|_\infty\le Ch\|v\|_{H^1}.
$$

Apply this to \(u_*\) and apply the uniform \(L^2\)-to-\(L^\infty\) bound on \(I_h\) to (4). Since \(y_{I,h}=I_hg_h\) and \(y_*=Gu_*\), this proves (1).

## 3. A fixed reference witnesses the sharp order

Choose a real normalized eigenfunction \(e\) with \(Ae=\lambda e\) and \(B^*e\ne0\). In the original model this is possible for every nontrivial open actuator, since the eigenfunctions are complete and \(B\ne0\). More generally use a complex eigenfunction if the system is complex. Take \(r(t)=e\) constant. Other time modes of the continuous optimum vanish by the independent Fourier normal equations, and with \(G_0=A^{-1}B\) its constant state \(y_0\) has coefficient

$$
\gamma=\langle e,y_0\rangle
=\|(I+G_0^*G_0)^{-1/2}G_0^*e\|^2>0.
$$

On each open cell the scalar coefficient of the physical impulsive state has the form \(z(jh+s)=a_j e^{-\lambda s}\). In particular for \(0<s<h/2\),

$$
\gamma(1-e^{-\lambda h/2})
\le |z(jh+s+h/2)-\gamma|+ e^{-\lambda h/2}|z(jh+s)-\gamma|.
$$

This is the triangle inequality for the exact homogeneous evolution over half a cell. Its left side is bounded below by \(ch\). Taking the supremum gives (2) at \(p=\infty\). For finite \(p\ge1\), take the scalar \(L^p\) norm over the union of the first halves of all cells and use the triangle inequality. Those halves and their shifts are disjoint sets of total measure \(T\), yielding (2). The projection onto \(e\) has norm one, so these are lower bounds in the original state norm for the genuine optimum, independent of its impulse sizes. Finally \(u_*\ne0\) is time constant and \(g_h=0\) on the first cell. Their control error there is exactly \(\sqrt h\|u_*\|\) in unnormalized time. This leaves the source's auxiliary square-root sharpness and the control rate intact while resolving the distinct state question.

The 2016 source proves the square-root full-actuator bound and weaker proper-actuator bounds on the optimal states. Bourdin–Trélat's later sampled-data results are for finite-dimensional held controls. Parabolic impulse-control FEM error work concerns different objectives such as prescribed isolated times or minimal time. The physical time-impulse optimizer, sharp uniform state exponent, and fixed-reference witness here retain the original problem's cost and grid. [Bourdin–Trélat](https://arxiv.org/abs/2302.02965), [minimal-time impulse FEM](https://doi.org/10.3934/dcdsb.2024045).
