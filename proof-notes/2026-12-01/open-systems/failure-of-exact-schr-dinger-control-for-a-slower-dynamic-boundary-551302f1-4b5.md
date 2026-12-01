# Failure of exact Schrödinger control for a slower dynamic boundary

[Research question card](../../../problems/open-systems/failure-of-exact-schr-dinger-control-for-a-slower-dynamic-boundary-551302f1-4b5.md)

## Original problem

Does the mixed-boundary Schrödinger equation (4.1) remain exactly controllable by L² Dirichlet input on the exterior Dirichlet component when the dynamic inner-boundary diffusivity satisfies 0<δ<d?

Use the declared geometry including a smooth circular or spherical annulus with internal dynamic Wentzell coupling and only external Dirichlet input. The control space and ambient version are those of §4.1; vanishing drift/potential is an allowed specialization.

[arXiv:2505.14795v1 §5.1, last Schrodinger sentence, p. 15; Eq. (4.1), Definition 5, and Theorem 5](https://arxiv.org/pdf/2505.14795v1#page=15)

## Result

The strict $0<\delta<d$ Schrödinger question in Chorfi–Maniar–Morales, arXiv:2505.14795v1 §5.1, has a negative answer. For every $0<\delta<d$ and every $N\ge2$, choose the spherical annulus $1<|x|<R$ with $1<R<\sqrt{d/\delta}$. In the zero-drift, zero-potential instance of their Eq. (4.1), even control on the full exterior Dirichlet boundary cannot drive all states to zero at any $T>0$. The dynamic Wentzell condition is imposed on the entire inner sphere.

## Proof and verification

**Scope.** The strict \(0<\delta<d\) Schrödinger question in Chorfi–Maniar–Morales, arXiv:2505.14795v1 §5.1, has a negative answer. For every \(0<\delta<d\) and every \(N\ge2\), choose the spherical annulus \(1<|x|<R\) with \(1<R<\sqrt{d/\delta}\). In the zero-drift, zero-potential instance of their Eq. (4.1), even control on the full exterior Dirichlet boundary cannot drive all states to zero at any \(T>0\). The dynamic Wentzell condition is imposed on the entire inner sphere.

## The same spatial operator and its exact modes

Write \(\Gamma_1=\{|x|=1\}\) for the dynamic boundary and \(\Gamma_0=\{|x|=R\}\) for the controlled exterior. The inner ball is strongly convex, and the weight \(\psi_0(x)=|x|^2\) in the source's Eq. (2.2) makes its control set \(\Gamma_\star\) exactly \(\Gamma_0\). The homogeneous spatial operator is

$$
 A(u,u_\Gamma)=(-d\Delta u,-\delta\Delta_\Gamma u_\Gamma+d\partial_\nu u)
$$

on \(\mathcal H=L^2(\Omega)\oplus L^2(\Gamma_1)\), with \(u_\Gamma=u|_{\Gamma_1}\) and \(u=0\) on \(\Gamma_0\). Its closed positive form is

$$
 \mathfrak a(U,U)=d\int_\Omega|\nabla u|^2+\delta\int_{\Gamma_1}|\nabla_\Gamma u_\Gamma|^2 .
$$

Its form domain \(\mathcal V\) is \(H^1(\Omega)\oplus H^1(\Gamma_1)\) with the same trace and exterior conditions. The graph trace constraints are closed, the form norm is equivalent to the product \(H^1\) norm for fixed positive \(d,\delta\), and this domain is dense in \(\mathcal H\). For the latter statement, compactly supported smooth bulk data are dense in the bulk component, and smooth surface data can be realized by thin extensions whose bulk \(L^2\) norms vanish. Integration by parts gives the specified operator on smooth compatible pairs, and the Schrödinger equation with homogeneous exterior trace is \(i\dot U=AU\).

Let \(Y_\ell\) be a spherical harmonic of degree \(\ell\), with unit norm on \(\Gamma_1\), and set \(\nu_\ell=\ell(\ell+N-2)\). In its separated radial sector the squared Hilbert norm and spatial quadratic form are

$$
 \int_1^R |f|^2 r^{N-1}\,dr+|f(1)|^2,\qquad
 d\int_1^R\left(|f'|^2+\frac{\nu_\ell}{r^2}|f|^2\right)r^{N-1}\,dr
 +\delta\nu_\ell |f(1)|^2,
$$

where \(f\in H^1(1,R)\) with \(f(R)=0\). The minimum of their quotient is attained by compact embedding into the norm space and lower semicontinuity of the form. It admits a real nonnegative minimizer because taking the absolute value preserves the denominator and does not increase the form. Let \(\lambda_\ell\) be this minimum. The radial equation and boundary conditions are

$$
 -d\left(f''+\frac{N-1}{r}f'-\frac{\nu_\ell}{r^2}f\right)=\lambda_\ell f,
 \qquad -d f'(1)+\delta\nu_\ell f(1)=\lambda_\ell f(1),\qquad f(R)=0.
$$

The minus sign at the inner sphere is the outward normal of the annulus. Smoothness follows from the radial equation. If \(f(1)=0\), the dynamic condition would also give \(f'(1)=0\), forcing \(f\equiv0\). The same uniqueness argument at an interior point where a nonnegative minimizer vanishes gives strict interior positivity. Normalize \(f_\ell(1)=1\). The resulting pair \(W_\ell=(f_\ell Y_\ell,Y_\ell)\) is an exact eigenfunction of the full coupled spatial operator. This follows directly from the displayed differential equations or by separation in the form.

The Rayleigh trial \(e^{-\ell(r-1)}\chi(r)\), with a fixed smooth \(\chi(1)=1\), \(\chi(R)=0\), gives

$$
 0\le \lambda_\ell\le \delta\nu_\ell+C\ell\qquad(\ell\ge1).
$$

The bulk term of the trial is \(O(\ell)\) because the gradient and angular terms are bounded by \(C(1+\ell^2)e^{-2\ell(r-1)}\), whose radial integral is \(O(\ell)\). The boundary term is exactly \(\delta\nu_\ell\), and the squared norm is at least one.

## Exponentially small normal derivative at the actual control boundary

Set \(g_\ell(r)=r^{(N-1)/2}f_\ell(r)\). Then

$$
 g_\ell''(r)=
 \left(\frac{\nu_\ell+(N-1)(N-3)/4}{r^2}
 -\frac{\lambda_\ell}{d}\right)g_\ell(r).
$$

Because \(R^{-2}>\delta/d\), the coefficient is at least \(c^2\ell^2\) on the full annulus for some \(c>0\) and all sufficiently large \(\ell\). In fact its lower bound is \((R^{-2}-\delta/d)\nu_\ell-C'\ell-C''\). The positive \(g_\ell\) is convex, \(g_\ell(1)=1\), and \(g_\ell(R)=0\). Comparison for \(-\partial_r^2+c^2\ell^2\) with \(e^{-c\ell(r-1)}\) gives

$$
 0\le g_\ell(r)\le e^{-c\ell(r-1)} .
$$

For clarity, the difference from the comparison function has nonpositive endpoint values and satisfies \((-\partial_r^2+c^2\ell^2)(g_\ell-e^{-c\ell(r-1)})\le0\). It therefore cannot have a positive interior maximum. If \(r_*=(1+R)/2\), convexity yields

$$
 0\le -g_\ell'(R)\le \frac{g_\ell(r_*)}{R-r_*}
 \le (R-r_*)^{-1}e^{-c\ell(r_*-1)} .
$$

Since \(g_\ell(R)=0\), the exterior derivative of \(f_\ell\) is \(R^{-(N-1)/2}g_\ell'(R)\). This radial prefactor cancels the scaling of the unit angular function in the exterior surface \(L^2\) norm. Consequently for \(E_\ell=W_\ell/\|W_\ell\|_\mathcal H\), with \(\|W_\ell\|_\mathcal H\ge1\), there are constants \(C_1,\tau>0\) such that

$$
 \|\partial_\nu (E_\ell)_{\rm bulk}\|_{L^2(\Gamma_0)}
 \le C_1e^{-\tau\ell}.
$$

## Failure for an explicit admissible initial state

Use \(U_0=\sum_{\ell\ge1}\ell^{-2}E_\ell\). Different angular degrees are orthogonal in the Hilbert and form products. The Rayleigh bound implies \(\lambda_\ell\le C(1+\ell^2)\), so \(U_0\) belongs even to \(\mathcal V\) and thus to the source's transposition state space \(\mathcal V'\).

Against the homogeneous adjoint solution \(e^{-i\lambda_\ell t}E_\ell\), the transposition identity (equivalently Green's identity for smooth controls, then continuity) gives, if \(U(T)=0\),

$$
 \ell^{-2}
 =
 d\left|\int_0^T\int_{\Gamma_0}
 h(t,x)\,\overline{e^{-i\lambda_\ell t}
 \partial_\nu (E_\ell)_{\rm bulk}(x)}\,dS\,dt\right|
 \le d\sqrt T\|h\|_{L^2((0,T)\times\Gamma_0)}C_1e^{-\tau\ell}.
$$

Here the dynamic-boundary Green terms cancel by the inner trace relation, so the only input term is exactly the exterior Dirichlet value paired with the outer normal derivative of the adjoint mode. A fixed finite-energy control cannot meet this inequality for unbounded \(\ell\). This one state cannot be driven to zero at any positive time. Equivalently, the modes violate the source's Eq. (4.10) with \(\Gamma_\star=\Gamma_0\), since their normalized state norm is one and their flux observations tend to zero exponentially.

## Scope and antecedents

The original explicitly distinguishes strict slower surface diffusion for Schrödinger from the known wave obstruction and the separate equal-speed question. This proof uses actual eigenmodes of the original coupled Schrödinger generator on a legal thin annulus. There is zero spectral residual at the dynamic boundary and zero interior residual. Baudouin–Dardé–Ervedoza–Mercado, Theorems 1.4 and 2.4, instead disprove a wave resolvent bound by a constructed radial test, with an explicit possible inner-boundary residual \(g_{k_n}\) in §4. Their final contradiction divides by a diverging wave-energy factor and does not, as stated, provide the exact Schrödinger time-harmonic observation inequality used here. Mercado–Morales's positive Schrödinger boundary-control proof uses \(\delta>d\). Author-site and focused same-scope searches found no published strict-slow Schrödinger obstruction for Eq. (4.1).

The argument uses the same bulk-plus-surface angular decomposition as #21684, but the thin annulus and the positive surface form change the spectral speed from \(O(\ell)\) to \(O(\ell^2)\). The output being controlled is an exterior normal derivative, which is bounded via a forbidden radial interval rather than either of the heat observation operators. The argument leaves equal speeds and inverse stability open.

[Chorfi–Maniar–Morales §5.1, p. 15](https://arxiv.org/pdf/2505.14795v1#page=15). [Their Eq. (4.1) and Definition 5, p. 11](https://arxiv.org/pdf/2505.14795v1#page=11). [Theorem 7 and observability Eq. (4.10), p. 13](https://arxiv.org/pdf/2505.14795v1#page=13). [Mercado–Morales 2023, §2.3 transposition and §4 exact-control duality](https://arxiv.org/pdf/2301.02573v1#page=13). [Baudouin–Dardé–Ervedoza–Mercado, Theorem 2.4 and §4](https://imar.ro/journals/Mathematical_Reports/Pdfs/2022/1-2/5.pdf#page=18).
