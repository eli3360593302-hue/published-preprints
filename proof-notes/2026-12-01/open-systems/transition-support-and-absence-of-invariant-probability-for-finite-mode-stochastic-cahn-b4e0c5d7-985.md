# Transition support and absence of invariant probability for finite-mode stochastic Cahn–Hilliard

[Research question card](../../../problems/open-systems/transition-support-and-absence-of-invariant-probability-for-finite-mode-stochastic-cahn-b4e0c5d7-985.md)

## Original problem

For the stochastic Cahn–Hilliard equation in (6.1), determine irreducibility and full support of transition probabilities, and whether invariant probability measures exist, using exactly the same H0 Fourier directions and independent Brownian motions as specified in the question.

Real polynomial u^3-u, periodic d-dimensional torus, actual finite H0 from Theorem 1.2 including constant and coordinate unit sine/cosine, independent nondegenerate noise coordinates, no subsequent mean projection.

[v4 §6.3 Eq. (6.1) and following paragraph, pp. 38–39](https://arxiv.org/pdf/2512.12562v4#page=38)

## Result

Transition support and absence of invariant probability for finite-mode stochastic Cahn–Hilliard.

Use exactly the finite Fourier space $H_0=\operatorname{span}_{\mathbb R}\{1,\sin x_j,\cos x_j:1\le j\le d\}$ of the source's Theorem 1.2. Take a spanning list $\eta_i\in H_0$ with independent standard Brownian coordinates. All results concern the literal nonconservative-in-mean forcing of Eq. (6.1). In $d>3$ we also show positive probability of hitting any $H^k$ target before a strong exit, at each prescribed time, from each $H^k$ initial datum. This claim uses global weak states and a positive probability strong event. Global strong well-posedness in $d>3$ lies outside the statement.

## Proof and verification

Equation (6.1) has full transition support at every positive time on \(H^{-1}(\mathbb T^d)\) in every finite dimension. It has no invariant probability. The original noise forces the constant Fourier mode, so spatial mass performs a nondegenerate Brownian motion. In dimensions \(d\le3\), the same full transition support holds in every integer \(H^k\) with \(k>d/2\) from any initial state there. [Hernández-Santamaría, Majumdar and de Teresa, arXiv:2512.12562v4, §6.3, pp. 38–39](https://arxiv.org/pdf/2512.12562v4#page=38)

**Scope.** Use exactly the finite Fourier space \(H_0=\operatorname{span}_{\mathbb R}\{1,\sin x_j,\cos x_j:1\le j\le d\}\) of the source's Theorem 1.2. Take a spanning list \(\eta_i\in H_0\) with independent standard Brownian coordinates. All results concern the literal nonconservative-in-mean forcing of Eq. (6.1). In \(d>3\) we also show positive probability of hitting any \(H^k\) target before a strong exit, at each prescribed time, from each \(H^k\) initial datum. This claim uses global weak states and a positive probability strong event. Global strong well-posedness in \(d>3\) lies outside the statement.

## 1. A global pathwise solution for every continuous driver

Use normalized torus volume and set \(A=-\Delta\). Write the equation in additive integral form with
\(Z(t)=\sum_i\eta_i W_i(t)\) and \(Z(0)=0\). Construct it first with an arbitrary \(Z\in C_0([0,T];H_0)\). For \(u_0\in H^{-1}\), put \(m=\overline{u_0}\), \(z=m+Z\), and \(v=u-z\). Then \(v\) has mean zero and solves
$$
v_t=-A^2(v+z)-A\big((v+z)^3-(v+z)\big),\qquad v(0)=u_0-m . \tag{1}
$$
On the mean-zero space use the homogeneous \(H^{-1}\) norm \(\|w\|_{-1}=\|A^{-1/2}w\|_2\), equivalent to the usual inhomogeneous norm there. Test the mean-zero equation in this pivot against \(\varphi\), so the pairings on the right are \(-\langle\nabla(v+z),\nabla\varphi\rangle\) and \(-\int [(v+z)^3-(v+z)]\varphi\).

Project onto finitely many nonconstant Fourier modes, including the nonconstant modes of \(H_0\). Test by the Galerkin state in the pivot. The pointwise bound \((a+b)^3a\ge c a^4-Cb^4\), obtained by Young's inequality, and absorption of the remaining quadratic term into the quartic bound give
$$
\sup_{t\le T}\|v(t)\|_{-1}^2
 +\int_0^T\big(\|\nabla v\|_2^2+\|v\|_4^4\big)\,dt
 \le C(T,\|z\|_{C_tH_0})(1+\|v(0)\|_{-1}^2). \tag{2}
$$
The notation \(\|\cdot\|_{H_0}\) denotes any fixed norm on this finite-dimensional space. In particular the finite systems cannot blow up. For large integer \(M\), \(H^M\hookrightarrow W^{2,4}\) and Fourier projection is bounded uniformly on \(H^M\). The physical time derivative in (1) is thus bounded along the Galerkin sequence in \(L^{4/3}_tH^{-M}\). Compactness of \(H^1\hookrightarrow L^2\), the time-derivative bound, and Aubin–Lions give strong \(L^2_tL^2\) convergence along a subsequence. The a.e. limit and the uniform \(L^{4/3}\) bound on the cubic identify its weak limit. Testing against finite Fourier sums and then smooth test functions passes (1) to the limit. Each Fourier coefficient has its prescribed initial value. The Fourier equations and the uniform \(L^\infty_tH^{-1}\) bound give one weakly continuous pivot representative at every time.

Here is the pivot chain rule also used below. In the weak equation write the pivot derivative as the sum of an \(L^2_t(H^1)^*\) functional and an \(L^{4/3}_t(L^4)^*\) functional. Convolve in space with a symmetric smooth approximate identity \(J_\varepsilon\), commuting with \(A\). The usual Hilbert-space energy identity for \(J_\varepsilon v\) holds, since its time derivative is integrable in the pivot. Express its right-hand side by testing the unsmoothed weak equation against \(J_\varepsilon^2 v\). This converges strongly in \(L^2H^1\cap L^4L^4\). The endpoint smoothed norms converge at each fixed time by the weakly continuous pivot representative and the approximate identity property on \(H^{-1}\). The resulting energy identity makes the pivot norm continuous, hence \(v\in C([0,T];H^{-1})\). This argument uses convolution bounded on \(L^4\); it does not require \(L^4\) bounds on the Galerkin projections.

For two solutions \(u_i=v_i+z_i\) set \(D=v_1-v_2\), \(c=z_1-z_2\). The same pivot identity for \(D\) has the cubic pairing
$$
-\int (u_1^3-u_2^3)D
=-\int (u_1^3-u_2^3)(u_1-u_2)+\int (u_1^3-u_2^3)c .
$$
The first term is nonpositive and the second is bounded by \(\|c\|_\infty(\|u_1\|_4^3+\|u_2\|_4^3)\). The last factor has uniformly bounded time integral on bounded sets of \((u_i(0),Z_i)\) by (2). Since \(\|D\|_2^2\le \epsilon\|\nabla D\|_2^2+C_\epsilon\|D\|_{-1}^2\), the linear terms give, after integration and Gronwall,
$$
\sup_{t\le T}\|D(t)\|_{-1}^2
\le C_{T,R}\big(\|D(0)\|_{-1}^2+\|c\|_{C_tH_0}+\|c\|_{C_tH_0}^2\big). \tag{3}
$$
Here \(R\) bounds the initial states and drivers. Specifically, the extra gradient pairing is at most \(\tfrac14\|\nabla D\|_2^2+C\|\nabla c\|_2^2\), and the linear potential difference contributes \(\|D\|_2^2+\langle c,D\rangle\), bounded by the same interpolation and \(C\|c\|_2^2\). From \(u_1-u_2=D+c\) we get continuity of the solution map \((u_0,Z)\mapsto u\) into \(C_tH^{-1}\). Crucially, when the drivers and initial means agree, \(c=0\) and the Lipschitz bound depends only on \(T\), since the cubic pairing then contributes only its nonpositive term.

Uniqueness makes the solution causal and consistent under restarting (1) with a driver increment. For Brownian \(Z\) this yields a global adapted Markov process, since future increments of the finite-dimensional Brownian motion are independent of the past. The continuous solution map and bounded convergence give the Feller property on \(H^{-1}\).

## 2. Endpoint support in every dimension

The Gaussian law of \(Z\) has support \(C_0([0,T];H_0)\) in the uniform norm. In an orthonormal spatial basis the covariance of its increments is positive definite because the \(\eta_i\) span \(H_0\). The ordinary Brownian support property follows, for example, by approximating paths by polygons, using positive Gaussian densities at the vertices and positive independent Brownian bridge small balls on the partition intervals. An integrated deterministic \(H_0\)-valued control is an admissible driver for this support property. A controlled strong solution coincides with the weak solution from §1 up to its strong lifetime by uniqueness.

Let \(u_0\in H^{-1}\) and choose a ball \(B(g,\epsilon)\subset H^{-1}\). Approximate \(u_0\) in \(H^{-1}\) by a smooth \(u'_0\) of the same mean, with error \(<\epsilon/(3C_T)\), where \(C_T\) is the driver-independent same-mean continuity constant above. Approximate \(g\) by a smooth \(g'\) within \(\epsilon/3\). Theorem 1.2 of the source gives an \(H_0\)-controlled trajectory from \(u'_0\) ending within the remaining margin of \(g'\) at time \(T\) in \(H^k\), hence in \(H^{-1}\) after tightening the tolerance. Apply its same integrated driver \(Z_*\) to \(u_0\). The uniform same-driver bound implies that this endpoint lies in \(B(g,\epsilon)\). By (3), a uniform open ball about \(Z_*\) gives endpoints in the same ball. It has positive Brownian probability. This works for every \(u_0\), \(T>0\), \(g\), and \(\epsilon\). [The original actuator and controllability theorem](https://arxiv.org/pdf/2512.12562v4#page=5)

## 3. Higher Sobolev topology and exact path support

For integer \(k>d/2\), the map \(N(u)=-A(u^3-u)\) is locally Lipschitz \(H^k\to H^{k-2}\), and \(e^{-tA^2}:H^{k-2}\to H^k\) has bound \(C_Tt^{-1/2}\) on \(0<t\le T\). The mild equation for \(v=u-Z\) with forcing \(-A^2Z+N(v+Z)\) has a unique local \(C_tH^k\) solution by contraction. On any interval with a fixed reference strong solution, stop in an \(H^k\) ball containing it. Subdivide with \(\int_0^\theta C_TL s^{-1/2}\,ds<1/2\) for the corresponding Lipschitz constant \(L\). On each subinterval the difference is bounded by twice its initial difference plus \(C\|Z-Z_*\|_{C_tH_0}\). Finite iteration ensures that nearby drivers have full strong lifetime through \(T\) and give close trajectories uniformly in \(H^k\). This proves positive probability strong endpoint neighborhoods in all dimensions by using the source's controlled reference trajectory from the given \(H^k\) initial state.

For \(d\le3\) the strong solution is global for every such continuous driver. On its existence interval put
$$
\mu=-\Delta v+v^3-v,\qquad
F=3v^2Z+3vZ^2+Z^3-Z-\Delta Z .
$$
Then \(v_t=\Delta(\mu+F)\). Its free energy is \(E(v)=\int (\tfrac12|\nabla v|^2+\tfrac14v^4-\tfrac12v^2)\). Up to adding a fixed constant it controls \(\|\nabla v\|_2^2+\|v\|_4^4+1\) from below. For strictly positive times the needed derivatives follow on each compact subinterval by the mild smoothing estimate and bootstrapping the algebra: the convolution gains any fixed number of derivatives below two on the preceding \(H^s\), and \(Z\) is continuous with values in every spatial Sobolev space. Bootstrap from \(k>d/2\) with time cutoffs away from zero, which also makes \(v\) continuously differentiable into sufficiently low Sobolev spaces by (1). Therefore
$$
\frac{d}{dt}E(v)+\|\nabla\mu\|_2^2
=-\langle\nabla\mu,\nabla F\rangle,\qquad
\|\nabla F\|_2^2\le C_{Z,T}\big(1+\|v\|_4^4+\|\nabla v\|_2^2+\|v\nabla v\|_2^2\big). \tag{4}
$$
Use
$$
\langle\nabla\mu,\nabla v\rangle
=\|\Delta v\|_2^2+3\|v\nabla v\|_2^2-\|\nabla v\|_2^2 .
$$
Young's inequality with arbitrarily small squared \(\|\nabla\mu\|_2\) coefficient in this identity absorbs that part of the last term of (4). The remaining terms are bounded by a multiple of \(1+E(v)\) after adding a constant to the energy. Integrate and send the initial positive time down to zero, using \(H^k\) continuity and the embedding in \(H^1\cap L^4\). This bounds \(v\) in \(H^1\cap L^4\) on every bounded time interval up to any putative finite blow-up. For \(d\le3\), the \(H^1\hookrightarrow L^6\) embedding bounds \((v+Z)^3-(v+Z)\) uniformly in \(L^2\). Its Laplacian is bounded in \(H^{-2}\), so the Duhamel smoothing exponent \((s+2)/4<1\) gives a uniform \(H^s\) bound away from time zero for every \(s<2\). Choose \(d/2<s<2\). The algebra smoothing bootstrap just described then bounds \(H^k\) up to any finite blow-up, contradicting the local continuation criterion. This gives a global \(H^k\) Feller Markov process and full transition support there.

In these strong global dimensions the uniform trajectory support can also be described exactly. For each \(\psi\in C([0,T];H^k)\) with \(\psi(0)=u_0\), form its actual integrated residual in \(H^{k-4}\):
$$
R_\psi(t)=\psi(t)-u_0+
 \int_0^t\big(A^2\psi(s)+A(\psi(s)^3-\psi(s))\big)\,ds . \tag{5}
$$
Then
$$
\psi\in\operatorname{supp}\operatorname{Law}\big(u|_{[0,T]}\big)
\quad\Longleftrightarrow\quad R_\psi(t)\in H_0\text{ for all }t. \tag{6}
$$
The true integrated equation gives necessity because the residual map is continuous into \(C_tH^{k-4}\) and the required membership is closed. For sufficiency, the residual is continuous as an \(H_0\)-valued path by finite-dimensional norm equivalence and starts at zero. Subtract it in (5), and apply variation of constants to each Fourier component. This is the strong mild equation with driver \(R_\psi\). The local comparison propagated along \(\psi\), and the Brownian support property, give positive probability of every uniform neighborhood. The same sufficient tube statement holds on a finite time interval for any given compatible strong path in higher dimensions.

The adjacent deterministic §6.2 result (#27356, Eq. (2)) gives one more return with the original driver. For \(1\le p<3\), any continuous \(H^k\)-valued \(\psi\) with the right initial value, and any \(\epsilon>0\), there is positive probability of a strong solution through \(T\) such that
$$
\|u-\psi\|_{L^p(0,T;H^k)}+\|u(T)-\psi(T)\|_{H^k}<\epsilon .
$$
Choose a controlled trajectory with strict margin in the deterministic inequality, then use the uniform continuity of the strong solution map locally around that trajectory. The paragraph above gives the full uniform support condition rather than just dense tracking in these weaker norms. The original stochastic endpoint conclusion relies only on Theorem 1.2 of the public source.

## 4. Stationarity and the role of the constant mode

For all weak or strong states the spatial average is
$$
\overline{u(t)}=\overline{u_0}+\sum_i\overline{\eta_i}\, W_i(t)
=\overline{u_0}+\sigma B_t,\qquad
\sigma^2=\sum_i|\overline{\eta_i}|^2>0,
$$
because the drift consists of Laplacians and the noise span contains \(1\). If an invariant probability existed on the state space, its mean marginal \(\nu\) would satisfy \(\widehat\nu(\xi)=\widehat\nu(\xi)e^{-t\sigma^2\xi^2/2}\) for every \(t>0\). Thus \(\widehat\nu(\xi)=0\) for every \(\xi\ne0\), contradicting continuity and \(\widehat\nu(0)=1\). This excludes all invariant probabilities under the literal dynamics, without any moment assumption.

Deleting the constant forcing changes the reachable dynamics as well. For the remaining first modes, the set of fields antisymmetric under \(x\mapsto x+\pi(1,\ldots,1)\) is invariant under the Laplacian, the odd cubic drift and every such driver. Starting at zero with that modified forcing, transitions remain in a closed proper subspace even within the mean-zero space. This follows by uniqueness in §1 after applying the symmetry to the solution. The projected process therefore loses unrestricted mean-zero irreducibility even though its averaging obstruction to stationarity disappears.

## Relation to prior results

The noise-to-control support argument is the standard additive-noise mechanism. The source's deterministic Fourier theorem supplies the reachability for this exact choice of modes. The proof above verifies the global phase space for using that mechanism and the strong support return. E and Liu's invariant-measure theorem explicitly assumes zero spatial mean for both the stochastic forcing and initial state. Goudenège and Manca also remove the constant noise, for a different singular-potential equation. These conditions exclude the mean Brownian motion of Eq. (6.1). The deterministic result of the current line in §6.2 is logically separate; its \(L^p\) estimate is used only for the additional weak-norm stochastic tube claim. [E–Liu, §3.3](https://web.math.princeton.edu/~weinan/pdf%20files/gibbsian%20dynamics%20invariant.pdf#page=23), [Goudenège–Manca, §1](https://arxiv.org/pdf/1412.2642#page=3)
