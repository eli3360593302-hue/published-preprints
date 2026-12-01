# Dyadic points observe the Dirichlet heat equation on the interval

[Research question card](../../../problems/open-systems/dyadic-points-observe-the-dirichlet-heat-equation-on-the-interval-8481d414-59f.md)

## Original problem

Is the Dirichlet heat equation on the interval (0,1) observable from the set of all 2^(-k), k>=1?

For every fixed T>0 and every L2 initial function, homogeneous Dirichlet condition, fixed countable set, pointwise supremum on that set integrated in L1 time, uniform bound of L-infinity terminal state. First question only; the separate second sentence asks square problems.

[arXiv:2407.20954v2 §3.5 Question 3.13 first sentence (also first open question in §1.2), original Eq. (1.2)](https://arxiv.org/html/2407.20954v2#S3.SS5)

## Result

For every $T>0$ and every initial datum in $L^2(0,1)$, the fixed spatial set $\omega_{\mathrm{exp}}=\{2^{-k}:k\ge1\}$ gives the exact terminal $L^\infty$ observability estimate with an $L^1$-in-time supremum observation.

## Proof and verification

**Scope.** For every \(T>0\) and every initial datum in \(L^2(0,1)\), the fixed spatial set \(\omega_{\mathrm{exp}}=\{2^{-k}:k\ge1\}\) gives the exact terminal \(L^\infty\) observability estimate with an \(L^1\)-in-time supremum observation.

This answers the first sentence of [Green–Le Balc'h–Martin–Orsoni, arXiv:2407.20954v2, Question 3.13](https://arxiv.org/html/2407.20954v2#S3.SS5) in the affirmative. Their §1.2 also lists this as a separate question. The distinct square-domain questions in the second sentence of Question 3.13 are outside the theorem.

## From scalar time moments to bounded time moments

Put \(\lambda_n=\pi^2 n^2\) and \(\phi_n(x)=\sqrt2\sin(n\pi x)\), \(n\ge1\). Write \(T=4\tau\). The positive square-root gaps are all \(\pi\). The biorthogonal-family bound of [Cannarsa–Martinez–Vancostenoble, arXiv:1706.02435v1, Theorem 2.1 and §3.1](https://arxiv.org/pdf/1706.02435v1#page=4) supplies \(q_n\in L^2(0,\tau)\) with
\[
\int_0^\tau q_n(s)e^{-\lambda_m s}\,ds=\delta_{nm},
\qquad \|q_n\|_2\le B_\tau e^{b_\tau n}.
\]
For these eigenvalues one may set their \(\gamma_{\min}=\pi/2\), \(\gamma_{\min}^*=\pi\) and \(N^*=1\). The theorem as printed uses \(e^{+\lambda_m s}\) and a squared norm containing \(e^{-2\lambda_n\tau}\). Time-reversal and multiplication by \(e^{\lambda_n\tau}\), exactly as in their §3.1, give the negative-exponential form above. This is the classical Fattorini–Russell time-moment input.

Extend \(q_n\) by zero, set \(g=\mathbf1_{[0,\tau]}\), and define
\[
d_n=\int_0^\tau e^{-\lambda_n s}\,ds=\frac{1-e^{-\lambda_n\tau}}{\lambda_n},
\qquad b_n=(q_n*g)/d_n .
\]
The support is \([0,2\tau]\). The Laplace transform of the convolution factors, so
\[
\int_0^{2\tau}b_n(s)e^{-\lambda_m s}\,ds=\delta_{nm}.
\]
Cauchy–Schwarz bounds the convolution pointwise. Since \(1-e^{-\lambda_n\tau}\ge 1-e^{-\pi^2\tau}>0\), there are finite \(C_\tau,c_\tau>0\) with
\[
\|b_n\|_\infty\le
\frac{\sqrt{\tau}\,\|q_n\|_2}{d_n}
\le C_\tau(1+\lambda_n)e^{c_\tau n}.
\]
The bounded kernels now pair directly with the original \(L^1\) observation.

## The exact fixed observation set

For each \(n=2^a m\) with \(m\) odd, take \(x_n=2^{-(a+1)}\). Then \(x_n\in\omega_{\mathrm{exp}}\) and \(|\phi_n(x_n)|=\sqrt2\). The set is fixed throughout the experiment. The choice of \(x_n\) takes place in evaluating the individual mode from the observed field. 

For an arbitrary \(u_0=\sum_m a_m\phi_m\in L^2(0,1)\), the solution at \(t>0\) is
\[
u(t,x)=\sum_{m\ge1} a_m e^{-\lambda_m t}\phi_m(x).
\]
The series converges absolutely and uniformly in \(x\) and \(t\in[\tau,3\tau]\) by Cauchy–Schwarz and the exponential summability at \(\tau>0\). Integrate \(u(\tau+s,x_n)\) against the bounded moment kernel \(b_n(s)\) to obtain
\[
|a_n|e^{-\lambda_n\tau}
\le \frac{\|b_n\|_\infty}{\sqrt2}
\int_\tau^{3\tau}\sup_{x\in\omega_{\mathrm{exp}}}|u(t,x)|\,dt .
\]
The supremum is measurable because the set is countable. Applying the uniform eigenfunction bound at \(T=4\tau\) therefore yields
\[
\|u(T,\cdot)\|_\infty
\le \left(\sum_{n\ge1}\|b_n\|_\infty e^{-3\tau\lambda_n}\right)
\int_0^T\sup_{x\in\omega_{\mathrm{exp}}}|u(t,x)|\,dt .
\]
The bracket is finite because its Gaussian decay dominates the linear exponential and polynomial factors. This proves the precise norm inequality (1.2). Any finite subset of the dyadic set has a common invisible eigenfunction: if \(K\) is its largest denominator exponent then \(\phi_{2^K}\) vanishes at every selected point.

## Prior scope

The closest starting point is the time-moment argument for one-dimensional point observation, including [Dolecki 1973, cited in §3.1 of the original source](https://arxiv.org/html/2407.20954v2#S3.SS1). Each individual dyadic point has infinitely many invisible modes. The paper's §3.2 spectral-inequality route treats polynomially accumulating sets; §3.5 asks the exact exponential set separately. The temporal biorthogonal bound above is existing. The return uses the mode-dependent but fixed-set sample \(2^{-(1+v_2(n))}\) and the bounded time kernels to satisfy the printed \(L^1\)-to-\(L^\infty\) inequality. Source/title/author and exponential/dyadic follow-up searches did not identify an exact prior resolution for this set. The public author version v2 supplies the exact question; the associated publication is [Pure and Applied Analysis 7 (2025), 639–660](https://doi.org/10.2140/paa.2025.7.639).
