# No uniform feedback stabilization for the boundary heat-to-wave cascade

[Research question card](../../../problems/open-systems/no-uniform-feedback-stabilization-for-the-boundary-heat-to-wave-cascade-5cbe2359-816.md)

## Original problem

Consider, for t>0 and 0<x<1, the cascade system z_t=z_xx, z_x(t,0)=0, z_x(t,1)=u(t), w_tt=w_xx, w_x(t,0)=z(t,0), and w(t,1)=0, with state (z,w,w_t) in X=L^2(0,1) x H^1_(1)(0,1) x L^2(0,1), where H^1_(1)(0,1)={f in H^1(0,1): f(1)=0}. Is it true that no possibly unbounded state feedback K:D(K) subset X -> C for the boundary control u(t)=K(z(t),w(t),w_t(t)), whose closed-loop system generates a C0-semigroup (T_K(t))_{t>=0} on X, can yield uniform exponential stability; namely, that there do not exist K, c>0, and lambda>0 such that for every Z^0 in X and every t>0, ||T_K(t)Z^0||_X <= c e^{-lambda t}||Z^0||_X?

[Section 1.3, Stabilization](https://arxiv.org/abs/2603.09829v1)

## Result

Davron–Lissy–Marx Eq. (1), over their complex state space, for every feedback allowed by Definition 3.12. The resulting semigroup has norm at least one in the energy norm at every fixed positive time. No admissibility of the closed-loop feedback or of its output is required.

## Proof and verification

**Scope.** Davron–Lissy–Marx Eq. (1), over their complex state space, for every feedback allowed by Definition 3.12. The resulting semigroup has norm at least one in the energy norm at every fixed positive time. No admissibility of the closed-loop feedback or of its output is required.

## Original question

[Davron–Lissy–Marx, arXiv:2603.09829v1](https://arxiv.org/html/2603.09829v1#S1.SS3), §1.3 immediately after (9) and footnote 5, distinguish nonstabilizability by open-loop controls from the conjectured impossibility of uniform exponential stabilization by a feedback. Definition 3.12 allows every operator K with \(A_K x=A_{-1}x+BKx\) on \(D(A_K)=\{x\in D(K):A_{-1}x+BKx\in X\}\) that generates a \(C_0\)-semigroup. Here \(A,B\) denote the source's calligraphic cascade and input operators. Heat is actuated at \(x=1\), and the coupling is \(w_x(0)=z(0)\) at the opposite end. The quantifier is over the full stated feedback class. A frequency-dependent family of test states must work without a norm bound on \(K\).

## 1. A common part of every closed-loop adjoint

Use \(X=L^2(0,1)\times H^1_{(1)}(0,1)\times L^2(0,1)\) with squared energy norm \(\|\varphi\|_2^2+\|\psi'\|_2^2+\|\eta\|_2^2\), and \(H^1_{(1)}=\{u\in H^1:u(1)=0\}\). This is the wave energy convention used for (7); equivalent norms give the same stability question.

For \(Y=(\varphi,\psi,\eta)\), the source's (7) gives \(A^*Y=(\varphi'',-\eta,-\psi'')\) on \(H^2\times H^2\times H^1\) with \(\psi(1)=\eta(1)=0\), \(\psi'(0)=0\), \(\varphi'(1)=0\), and \(\varphi'(0)=\eta(0)\). The input adjoint is \(B^*Y=\varphi(1)\) by Proposition 1.1 and the paragraph immediately preceding it.

For every \(Y\in D(A^*)\) with \(B^*Y=0\), and all \(x\in D(A_K)\), extrapolation duality with pivot \(X\) gives
\[
\langle A_Kx,Y\rangle_X
=\langle x,A^*Y\rangle_X+\langle Kx,B^*Y\rangle_{\mathbb C}
=\langle x,A^*Y\rangle_X.
\]
The generator domain is dense since \(A_K\) generates a \(C_0\)-semigroup. Thus \(Y\in D(A_K^*)\) and \(A_K^*Y=A^*Y\). The identity uses the open-loop pairing \(X_{-1},D(A^*)\); it requires no extension of \(B^*\) to the entire \(D(A_K^*)\).

## 2. High-frequency test states that annihilate the feedback

Let \(n\geq0\), \(\omega_n=(n+\tfrac12)\pi\), \(e_n(x)=\sqrt2\cos(\omega_n x)\), \(\lambda_n=i\omega_n\), and \(s_n=(1+i)\sqrt{\omega_n/2}\). Fix \(0<d<b<1\) and a real smooth cutoff \(\chi\) equal to one on \([0,d]\) and zero on \([b,1]\). Put
\[
\psi_n=\frac{e_n}{\sqrt2\,\omega_n},\qquad
\eta_n=-\lambda_n\psi_n,\qquad
\varphi_n(x)=-\frac{\eta_n(0)}{s_n}\chi(x)e^{-s_nx}.
\]
The pair \((\psi_n,\eta_n)\) has wave energy one, since \(\|e_n\|_2=1\) and \(\|e_n'\|_2=\omega_n\). Its two entries obey \(-\eta_n=\lambda_n\psi_n\), \(-\psi_n''=\lambda_n\eta_n\), and all their required endpoint conditions. We have \(\varphi_n'(0)=\eta_n(0)\) exactly and both \(\varphi_n(1)=\varphi_n'(1)=0\) exactly. Hence \(Y_n=(\varphi_n,\psi_n,\eta_n)\) belongs to the common adjoint domain from §1, with \(\|Y_n\|_X\geq1\).

Since \(s_n^2=\lambda_n\), the wave entries of \((A_K^*-\lambda_n)Y_n\) vanish and the first equals
\[
-\frac{\eta_n(0)}{s_n}[\chi''(x)-2s_n\chi'(x)]e^{-s_nx}.
\]
Here \(|\eta_n(0)|=1\), and the derivatives of \(\chi\) are supported in \([d,b]\). Its norm is therefore at most \(C_\chi e^{-d\sqrt{\omega_n/2}}\), with a constant uniform in \(n\) and \(K\). The residual is supported away from both endpoints. The construction uses the decaying heat solution near the coupling boundary and spends the cutoff error only where that solution is already exponentially small.

## 3. Return to the full semigroup question

On the Hilbert space \(X\) the adjoint semigroup is strongly continuous and its generator is \(A_K^*\). For fixed \(t>0\) let \(M_t=\sup_{0\leq r\leq t}\|T_K(r)\|<\infty\), by strong continuity and uniform boundedness. Differentiating \(r\mapsto e^{\lambda_n(t-r)}T_K(r)^*Y_n\) on the adjoint generator domain and integrating yields
\[
\big\|T_K(t)^*Y_n-e^{i\omega_nt}Y_n\big\|
\le tM_t\big\|(A_K^*-i\omega_n)Y_n\big\|.
\]
Divide by \(\|Y_n\|\ge1\) and send \(n\to\infty\). This gives \(\|T_K(t)\|\ge1\) for every fixed \(t\); in particular the operator norm cannot converge to zero. No exchange of the \(n\)-limit with a \(t\)-limit is used. If \(i\omega_n\) is in the resolvent set of \(A_K^*\), the same residual also gives \(\|(i\omega_n-A_K^*)^{-1}\|\ge C_\chi^{-1}e^{d\sqrt{\omega_n/2}}\). This statement does not rule out strong stability or decay measured from a generator-domain norm, which is what the source's Theorem 1.6 establishes for its feedback.

## Source comparison

The authors' [March 2026 author copy](https://cermics.gitlab.enpc.fr/lissy/Publi/CascadeHeatWave.pdf) still records the gap for Definition 3.12, and [Lissy's publications page](https://cermics.enpc.fr/~lissyp/Publi/index-eng.html) lists it as submitted. Their open-loop obstruction after (9) quantifies over locally square-integrable inputs, which cannot simply be substituted for Definition 3.12. [Rebarber–Zwart](https://doi.org/10.1007/BF01211556) is cited there for the open-loop notion. A neighboring [Lhachemi–Prieur–Trélat system](https://arxiv.org/abs/2601.16610) actuates the wave directly and uses a different cascade coupling, so its stabilization result has a different input/state contract. Davron's [September 2026 thesis notice](https://dauphine.psl.eu/formations/doctorat/soutenances/soutenance/contribution-au-controle-des-edps-regularite-regulation-de-sortie-et-systemes-cascades) identifies the same model, but its notice exposes no proof of the unrestricted feedback no-go; the thesis text was not independently obtained. Searches of the paper identifier, authors with exponential feedback, boundary heat-to-wave stabilizability and targeted GitHub/Lean results surfaced the author version and neighboring systems without a same-scope proof. This is a bounded priority check.
