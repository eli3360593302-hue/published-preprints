# Periodic impulse and held tracking for analytic semigroups

[Research question card](../../../problems/open-systems/periodic-impulse-and-held-tracking-for-analytic-semigroups-07e3b99c-460.md)

## Original problem

Extend the quantitative periodic optimal tracking comparison for genuine time impulses and piecewise-constant control to a general analytic semigroup on a Hilbert space, with bounded internal control, and return physical state and reconstructed control in the original comparison norms or their abstract energy counterparts.

Arbitrary Hilbert generator of an analytic C0 semigroup and bounded control port, fixed positive period, original L2 tracking and control penalties, L2 periodic reference, source impulse first-cell omission and exact periodic boundary. No exponential stability, invertibility of the period map, or absence of exact or approximate resonance may be assumed.

[Trélat–Wang–Zhang 15M1040670 §1.4 More general evolution equations, p.2794; arXiv:1509.05932v1 p.8](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=8)

## Result

Every analytic $C_0$-semigroup on a real or complex Hilbert state space, every fixed bounded control operator from a Hilbert control space, every period $T>0$, and every $L^2$ periodic tracking reference. Exact periodicity is imposed on the physical state. The source's impulse grid omits the impulse at time zero. The constants may depend on the system and period and are uniform in the reference and grid.

## Proof and verification

**Scope.** Every analytic \(C_0\)-semigroup on a real or complex Hilbert state space, every fixed bounded control operator from a Hilbert control space, every period \(T>0\), and every \(L^2\) periodic tracking reference. Exact periodicity is imposed on the physical state. The source's impulse grid omits the impulse at time zero. The constants may depend on the system and period and are uniform in the reference and grid.

**Original question.** Trélat–Wang–Zhang, *Impulse and sampled-data optimal control of heat equations, and error estimates*, §1.4, “More general evolution equations”, asks for the extension from the Dirichlet Laplacian to \(y'=Ay+\chi_\omega u\) for an analytic semigroup generator, explicitly including Neumann, Robin, mixed elliptic realizations and Stokes. The estimates to be extended are (1.19)–(1.25). We allow any bounded \(B\) in place of \(\chi_\omega\). [Journal author PDF, p. 8](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=8), [arXiv:1509.05932v1, p. 8](https://arxiv.org/pdf/1509.05932v1#page=8).

## 1. Statement

Let \(A\) generate an analytic semigroup on \(X\), let \(B\in\mathcal L(V,X)\), and fix \(r\in L^2(0,T;X)\). Write \((y_*,u_*)\) for the continuous optimum with \(y'=Ay+Bu\) and \(y(T)=y(0)\). The objective is

$$
F(y,u)=\tfrac12\|y-r\|_2^2+\tfrac12\|u\|_2^2.
$$

We use normalized time measure \(dt/T\) in this proof, which multiplies each objective by the same constant. Put \(h=T/n\). Write \((y_{I,h},g_h)\) for the impulse optimum, where \(g_h(t)=g_j\) on \([jh,(j+1)h)\), \(g_0=0\), the physical jump at \(jh\) is \(hBg_j\) for \(1\le j<n\), and \(y'=Ay\) between jumps. Its objective is \(F(y_{I,h},g_h)\), since the original impulse penalty is \(h^{-1}\) times the squared actuator inputs before applying \(B\). Write \((y_{H,h},u_{H,h})\) for the held optimum, with continuous forcing \(Bu_{H,h}\) and a free, constant control on every cell. All three optimal pairs exist and are unique. Put

$$
\mathcal W=H^1(0,T;X)\cap L^2(0,T;D(A)),
\qquad X_{\mathrm{tr}}=(X,D(A))_{1/2,2}.
$$

For a constant \(C\) independent of \(n,r\),

$$
\begin{aligned}
\|g_h-u_*\|_2+\|y_{I,h}-y_*\|_{L^\infty(0,T;X)}
 &\le C\sqrt h\,\|r\|_2,\\
|F(y_{I,h},g_h)-F(y_*,u_*)|
 &\le Ch\,\|r\|_2^2,\\
\|u_{H,h}-u_*\|_2+\|y_{H,h}-y_*\|_{\mathcal W}
 +\|y_{H,h}-y_*\|_{C([0,T];X_{\mathrm{tr}})}
 &\le Ch\,\|r\|_2,\\
0\le F(y_{H,h},u_{H,h})-F(y_*,u_*)
 &\le Ch^2\,\|r\|_2^2.
\end{aligned}
$$

The \(L^\infty\) bound controls both one-sided values at each impulse by the same estimate. In particular every finite \(L^p_tX\) state norm has the square-root bound. For smooth second-order elliptic realizations the graph norm and trace space give the usual spatial energy formulation, with the boundary conditions of the chosen realization. The proof uses the Hilbert graph norm itself, so it also applies before any PDE-domain identification.

## 2. Exact feasible space, including resonances

Complexify real spaces and preserve Fourier conjugation. Let \(\nu_\ell=2\pi\ell/T\). There is an integer \(L\) such that, for all \(|\ell|>L\), \(R_\ell=(i\nu_\ell-A)^{-1}\) exists and

$$
\|R_\ell\|\le C/(1+|\ell|),\qquad
\|AR_\ell\|\le C. \tag{1}
$$

Indeed, a real shift of an analytic generator has a sectorial resolvent estimate on a sector around the right half-plane. For sufficiently large \(|\nu|\), \(i\nu\) is outside the shifted spectral sector, uniformly in angle. The second estimate follows from \(AR_\ell=i\nu_\ell R_\ell-I\).

Let \(\Pi\) be time projection onto \(|\ell|\le L\). A pair \((u,z)\) is in \(\mathcal C\) when \(u\in L^2(0,T;V)\), \(z\in\Pi L^2(0,T;X)\), and

$$
z_\ell\in D(A),\qquad (i\nu_\ell-A)z_\ell=B u_\ell
\quad (|\ell|\le L). \tag{2}
$$

This defines a closed linear subspace of the Hilbert product with norm \(\|(u,z)\|^2=\|u\|_2^2+\|z\|_2^2\), by closedness of \(A\) in each of the finitely many constraints. It remains closed when \(i\nu_\ell-A\) has a kernel or a nonclosed range. Set \((Gu)_\ell=R_\ell B u_\ell\) on the high modes and zero otherwise. The exact physical continuous state is \(y=z+Gu\). Indeed, (1) gives the high-mode graph regularity and (2) controls the finitely many remaining graph coefficients by \(\|(u,z)\|\). The Fourier equation then gives the differential equation in \(L^2\), and the \(H^1\) representative is periodic. Conversely any periodic mild state with \(u\in L^2\) satisfies the Fourier equation first in the standard extrapolation space \(X_{-1}\); the equation puts every low coefficient in \(D(A)\), and the high coefficients are fixed by (1). To see the domain assertion, take \(\beta\) in the resolvent set used for the extrapolation norm. If \(x\in X\) and \(A_{-1}x\in X\), then \(x=(\beta-A)^{-1}(\beta-A_{-1})x\in D(A)\).

Orthogonality of high and low state yields

$$
\|u\|_2^2+\|z+Gu\|_2^2
=\|u\|_2^2+\|z\|_2^2+\|Gu\|_2^2. \tag{3}
$$

Thus the exact cost \(J(u,z)=F(z+Gu,u)\) has a bounded uniformly coercive Hessian on \(\mathcal C\). Its optimizer \(w_*=(u_*,z_*)\) satisfies \(\|w_*\|\le C\|r\|_2\) by the first-order identity or the zero trial. High control Fourier coefficients can be varied freely. With \(G_\ell=R_\ell B\) for \(|\ell|>L\), their normal equation reads

$$
(u_*)_\ell=(I+G_\ell^*G_\ell)^{-1}G_\ell^*r_\ell .
$$

By (1) and the finite low block this implies

$$
\|u_*\|_{H^1(0,T;V)}\le C\|r\|_2. \tag{4}
$$

The graph formulation gives an optimality system even if an \(L^2\) periodic adjoint with unrestricted state variations is unavailable. For example, take \(X=V=L^2(0,1)\), \(Ay(x)=-xy(x)\), \(B=\mathbf1_{(1/2,1)}\), and \(r(t,x)=\mathbf1_{(0,1/2)}(x)\). The optimum is zero. On the uncontrolled interval the zero-mode adjoint equation would require \(x p_0=\mathbf1_{(0,1/2)}\), which has no \(L^2\) solution. The estimates here do not require that multiplier. For the typical Neumann example, (2) keeps the zero-mode balance \(\int_0^T\langle Bu,\mathbf1\rangle\,dt=0\), with its independent spatial constant state.

## 3. Aligning the genuine impulse and continuous input

Let \(E_h\) be the cell-average projection and \(E_h^0\) the same projection followed by setting the first cell to zero. For \(g\) in the range of \(E_h^0\), define

$$
q_\ell=\frac1n\sum_{j=0}^{n-1}g_j e^{-2\pi i\ell j/n},\qquad
m_\ell=\frac{1-e^{-i\nu_\ell h}}{i\nu_\ell h},\quad m_0=1.
$$

The Fourier coefficient of the physical atom measure \(h\sum_jBg_j\delta_{jh}\) is \(Bq_\ell\), and the coefficient of the step control is \(g_\ell=m_\ell q_\ell\). When \(n>2L\), the operator

$$
J_h=I+\sum_{|\ell|\le L}(m_\ell^{-1}-1)\Pi_\ell
$$

is invertible, with \(\|J_h-I\|+\|J_h^{-1}-I\|\le Ch\) for small \(h\). Here \(\Pi_\ell\) projects onto the \(\ell\)-th time harmonic. The aligned continuous control \(u=J_h g\) has exactly the impulse low coefficients \(u_\ell=q_\ell\). Thus the impulse low state in (2) is the continuous low state for \(u\) with precisely the same compatibility conditions.

For the high impulse states put \((\mathcal I_hg)_\ell=R_\ell B q_\ell\), and put zero on the low modes. One has

$$
\|\mathcal I_hg-GJ_hg\|_2\le Ch\,\|g\|_2 . \tag{5}
$$

For the proof, choose one representative \(\rho\) of each residue modulo \(n\) with \(|\rho|\le n/2\). The discrete Hilbert-space Parseval identity is \(\sum_\rho\|q_\rho\|^2=\|g\|_2^2\). On nonexcluded \(\ell=\rho\), use \(|1-m_\ell|\le C|\ell|/n\) and (1). On \(\ell=\rho+kn\), \(k\ne0\), use \(|1-m_\ell|\le2\) and \(1+|\ell|\ge c n|k|\). Squaring and summing the high coefficients, their respective multipliers have squared sum at most \(Cn^{-2}\) for each \(\rho\). This proves (5).

We next verify the Fourier-defined state \(z+\mathcal I_hg\) is the physical impulsive state and compare it uniformly in time. Choose a real \(c\) such that \(\widehat A=A-cI\) generates an exponentially stable analytic semigroup. For the shifted generator the periodic kernel is

$$
K(s)=e^{s\widehat A}(I-e^{T\widehat A})^{-1},\qquad 0\le s<T.
$$

Invertibility follows by summing the exponentially convergent periodic orbit series. The kernel is bounded and satisfies \(\|K'(s)\|\le C/s\) for \(0<s<T\). Write \(\widehat G f(t)=\int_0^T K((t-s)\bmod T) f(s)\,ds\) for the distributed \(X\)-valued forcing, and \(\widehat I_h Bg(t)=\sum_j hK((t-jh)\bmod T)Bg_j\) for the physical shifted impulse evolution (right values). The distributed operator maps \(L^2_tX\) to \(C_t X\). Boundedness follows by Cauchy–Schwarz, and continuity follows by translation of the input in \(L^2\), after writing the convolution on the fixed interval.

The Fourier relations of the previous paragraphs imply, in \(L^2_tX\), that

$$
y_I=\widehat I_h Bg+c\widehat G y_I,\qquad
y_C=\widehat G(BJ_hg)+c\widehat G y_C ,
\quad y_I=z+\mathcal I_hg,\quad y_C=z+GJ_hg. \tag{6}
$$

For example, the corresponding shifted Fourier resolvent on each mode is \((i\nu_\ell-\widehat A)^{-1}\). The two terms in the formula for \(y_I\) have, respectively, the right-continuous shifted impulse trajectory and a continuous distributed trajectory as representatives. The resulting identity on every cell is the shifted variation-of-constants equation with bounded perturbation \(cI\). Uniqueness of that integral equation, or direct substitution of \(e^{tA}\), identifies the actual homogeneous evolution under \(A\) there. The jumps are precisely \(hBg_j\). With \(g_0=0\), the common endpoint has no jump. Conversely, testing any physical periodic impulse state in \(X_{-1}\) gives the same Fourier equations. This proves equality of the feasible physical pairs and the Fourier parametrization.

For all fixed \(t\), compare each atom in (6) with the integral of the shifted kernel over its cell with constant forcing \(Bg_j\). At most two cells intersect the kernel cut or have lag within \(h\) of zero, and their error weights have norm at most \(Ch\). Remaining weights at preceding lag between \(kh\) and \((k+1)h\) are at most \(Ch/k\), by integrating the kernel derivative, with at most two cells for each such \(k\ge1\). The same estimate covers lags close to \(T\), where the derivative is bounded. The sum of squared weights is at most \(Ch^2\). Since \(\sum_j\|g_j\|^2=n\|g\|_2^2\), Cauchy–Schwarz gives

$$
\|\widehat I_h Bg-\widehat G Bg\|_\infty
+\|\widehat G B(g-J_hg)\|_\infty
+\|c\widehat G(y_I-y_C)\|_\infty
\le C\sqrt h\,\|g\|_2. \tag{7}
$$

The second and third terms separately have order \(h\) by the alignment bound and (5). Combining (6)–(7) proves the desired sup-norm comparison on the same low state \(z\).

## 4. Approximation under the exact constraints

For small \(h\), minimize the continuous quadratic \(J\) on the closed restricted space

$$
\mathcal C_h^I=\mathcal C\cap(J_h\operatorname{ran} E_h^0\times\Pi L^2(0,T;X)).
$$

For the held approximation use \(\mathcal C_h^H=\mathcal C\cap(\operatorname{ran} E_h\times\Pi L^2(0,T;X))\). Denote the respective restrictions on the control variable by \(P_h^I=J_h E_h^0\) and \(P_h^H=E_h\), viewed as bounded maps on the full time space. On the low temporal space, \(\|v\|_{H^1}+\|v\|_\infty\le C_L\|v\|_2\) by finite harmonic support, with no dimension restriction on \(V\). For every \(v\in H^1\), ordinary cell averaging has error at most \(Ch\|v'\|_2\); discarding the first cell adds at most \(C\sqrt h\,\|v\|_\infty\). Consequently

$$
\|\Pi P_h^I\Pi-I_{\operatorname{ran}\Pi}\|\le C\sqrt h,\qquad
\|\Pi P_h^H\Pi-I_{\operatorname{ran}\Pi}\|\le Ch
$$

as operators on the low *control* space. Both have uniformly bounded inverses there for small \(h\). For either scheme correct \(P_h u_*\) by adding

$$
P_h v_h,\qquad
v_h=(\Pi P_h\Pi|_{\operatorname{ran}\Pi})^{-1}\Pi(u_*-P_h u_*).
$$

Now \(\Pi(P_hu_*+P_hv_h)=\Pi u_*\). Keeping the exact same \(z_*\) is feasible by (2). The distance of this trial to \(w_*\) is bounded by \(C\sqrt h\,\|r\|_2\) for impulses, and \(Ch\,\|r\|_2\) for holds, using (4).

Since \(\mathcal C\) is linear, the first variation of \(J\) at \(w_*\) vanishes in every feasible direction. The exact excess \(J(w)-J(w_*)\) is half the continuous Hessian norm squared of \(w-w_*\), equivalent to the product norm squared by (3). Comparison with the corrected trial proves the same error for the respective restricted continuous optimizers and its square for the restricted cost. For the held states, (1)–(2) give the error in \(\mathcal W\). The real interpolation trace theorem for \(H^1_tX\cap L^2_tD(A)\) gives the \(C_t X_{\mathrm{tr}}\) bound. This theorem applies to the densely embedded Hilbert couple \(D(A)\subset X\) with its graph norm.

For impulses, the true quadratic on \(\mathcal C_h^I\) is

$$
J_{I,h}(u,z)=F(z+\mathcal I_h J_h^{-1}u,J_h^{-1}u).
$$

By (5) and the alignment bound, its linear data map \((u,z)\mapsto(J_h^{-1}u,z+\mathcal I_hJ_h^{-1}u)\) differs in operator norm by at most \(Ch\) from \((u,z)\mapsto(u,z+Gu)\). It is uniformly bounded and coercive for small \(h\) by (3). This proves existence, uniqueness and a bound \(C\|r\|_2\) for its optimizer. On this ball the difference of the restricted gradient maps has norm at most \(Ch\|r\|_2\), by expanding the two affine normal equations. Pair the difference of the two optimality equations with the difference of the two restricted minimizers. Uniform coercivity yields distance at most \(Ch\|r\|_2\). The difference in quadratic values at either bounded optimizer is at most \(Ch\|r\|_2^2\), so the same holds for the difference in their minimum values. Combining this with the continuous restricted estimates gives the claimed impulse control and cost bounds. Finally, its associated aligned continuous state differs from \(y_*\) in \(\mathcal W\), hence in \(C_tX\), by \(C\sqrt h\,\|r\|_2\). Formula (7) transfers this to the physical impulsive state.

For the finitely many coarser \(n\), take the same exact parameterization in \((g,z)\), using \(q_\ell\) directly instead of the alignment. The low graph is closed, every high state map is bounded, and the high state has Fourier support orthogonal to \(z\). The Hessian is coercive by the analogue of (3) and there is a unique optimum in each case. The estimates follow after increasing \(C\) by the maximum over these \(n\), using (6) for the sup-norm state bound. The same reasoning without alignment applies to coarse held meshes. This proves the statement with no spectral exclusion.

## 5. Prior scope and reuse

Trélat–Zhang–Zuazua's continuous periodic tracking turnpike results assume stabilizability and detectability and do not approximate the original temporal actuators. Yan's periodic semilinear impulsive maximum principle studies the control problem already posed with impulses. Gong–Liang optimize an objective for measure-valued controls, of different cost and decision class here. Rosen–Wang's time sampling convergence concerns regulation and does not supply these exact periodic compatibility constraints and rates. See [Trélat–Zhang–Zuazua Thms. 2 and 5](https://arxiv.org/pdf/1610.01912), [Yan](https://doi.org/10.1016/S0252-9602(16)30044-3), [Gong–Liang](https://arxiv.org/abs/2404.02546), [Rosen–Wang](https://doi.org/10.1137/0330052).

Equation (7) reuses the actual-trajectory kernel comparison in #27264, Eq. (4), with an exponentially stable shift. Equation (5) uses the impulse/hold Fourier alias relation also used in #27273, §5, now with the bounded port and high analytic resolvent. The new step is the exact closed low-mode graph and control moment repair, which let these comparisons return to the same physical optimizer even when the original periodic evolution is resonant. No semilinear dynamics, unbounded \(B\), or variable \(B(t)\) is used.
