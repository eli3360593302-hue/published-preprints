# Fixed-horizon null-controllable data for the Dirichlet-controlled two-heat cascade

[Research question card](../../../problems/open-systems/fixed-horizon-null-controllable-data-for-the-dirichlet-controlled-two-heat-cascade-bacbd626-7e3.md)

## Original problem

Establish a fixed-horizon analogue of Theorem 2.7 for the two-heat cascade with real bounded internal multiplication coupling and one Dirichlet control acting on the second equation at x=0, in the natural H^-1 pivot.

Keep beta in real L^infty(0,pi), homogeneous Dirichlet elsewhere, one scalar boundary L^2(0,T) control, every fixed T>0, H^-1 heat/extrapolation scale. Include Ik=0 where first boundary mode costs infinity unless its target coefficient vanishes.

[arXiv v1 Section 4 paragraph Boundary control, pp. 28–29, original expected fixed-horizon counterpart of Theorem 2.7](https://arxiv.org/pdf/2610.14134v1#page=29)

## Result

This proves the fixed-horizon boundary analogue proposed in Lhachemi, Prieur and Trélat §4 for every $T>0$, every real $\beta\in L^\infty(0,\pi)$, and a scalar $L^2(0,T)$ Dirichlet control on the second component at $x=0$. It gives the expected $k^{-2}$-weighted spectral scales in the $H^{-1}$ pivot, the necessary and sufficient Gaussian-scale inclusions, refined necessary weights, and an exact finite-Gram test for individual data. The characterization also includes $I_k=0$. [Original §4 boundary-control paragraph](https://arxiv.org/pdf/2610.14134v1#page=28).

## Proof and verification

**Scope.** This proves the fixed-horizon boundary analogue proposed in Lhachemi, Prieur and Trélat §4 for every \(T>0\), every real \(\beta\in L^\infty(0,\pi)\), and a scalar \(L^2(0,T)\) Dirichlet control on the second component at \(x=0\). It gives the expected \(k^{-2}\)-weighted spectral scales in the \(H^{-1}\) pivot, the necessary and sufficient Gaussian-scale inclusions, refined necessary weights, and an exact finite-Gram test for individual data. The characterization also includes \(I_k=0\). [Original §4 boundary-control paragraph](https://arxiv.org/pdf/2610.14134v1#page=28).

## 1. Boundary modes and the \(H^{-1}\) return

Let \(A(y_1,y_2)=(y_1''+\beta y_2,y_2'')\) denote the homogeneous Dirichlet generator. The controlled solution has \(y_2(t,0)=u(t)\), with the other boundary data zero. Work with the \(H^{-1}\)–\(H_0^1\) dual pairing on \((0,\pi)\) for both components. Let
$$
\gamma=\sqrt{2/\pi},\qquad \phi_k(x)=\gamma\sin(kx),\qquad
I_k=\int_0^\pi\beta\phi_k^2.
$$
Following original Eq. (9), let \(\psi_k\) be the unique solution orthogonal to \(\phi_k\) of
$$
(-\partial_x^2-k^2)\psi_k=(\beta-I_k)\phi_k,\qquad
\psi_k(0)=\psi_k(\pi)=0.
$$
It belongs to \(H^2\cap H_0^1\). Put \(\xi_k=\psi_k-\psi_k'(0)\phi_k/(\gamma k)\). Then \(\xi_k'(0)=0\), and the adjoint chain in the boundary-normalized basis is
$$
\Psi_{1,k}=(\phi_k,\xi_k),\qquad
\Psi_{2,k}=(0,\phi_k),\qquad
(A^*+k^2)\Psi_{1,k}=I_k\Psi_{2,k},\quad
(A^*+k^2)\Psi_{2,k}=0 .
\tag{1}
$$
For smooth adjoint data the boundary observation from Green's identity is \(z_2'(0)\). Thus it vanishes on \(\Psi_{1,k}\) and equals \(\gamma k\) on \(\Psi_{2,k}\).

This choice of coordinates is bounded in the required Sobolev spaces. With \(f_{\ell k}=\langle(\beta-I_k)\phi_k,\phi_\ell\rangle\), the sine coefficients of \(\psi_k\) are \(f_{\ell k}/(\ell^2-k^2)\) for \(\ell\ne k\). Uniformly in \(k\),
$$
\|\psi_k'\|_{L^2}\le C\|\beta\|_\infty,\qquad
|\psi_k'(0)|\le\gamma\left(\sum_{\ell\ne k}\frac{\ell^2}{(\ell^2-k^2)^2}\right)^{1/2}
       \left(\sum_{\ell}|f_{\ell k}|^2\right)^{1/2}
\le C\|\beta\|_\infty .
$$
Here \(\ell/|\ell^2-k^2|\le|\ell-k|^{-1}\). The trace series agrees with the \(H^2\) derivative trace by convergence of the sine expansions in \(H^2\) for fixed \(k\). Consequently \(\|\xi_k'\|_{L^2}\le C\). The family \((\Psi_{j,k}/k)_{j,k}\) is the image of the standard \(H_0^1\) orthonormal basis \((\phi_ke_j/k)_{j,k}\) under \(I+K\), where \(K\) maps the first component to the second and has columns \(O(1/k)\) there. Hence \(K\) is bounded by the Hilbert–Schmidt estimate and \(K^2=0\). The family is a Riesz basis of \(H_0^1\), and if \(c_{j,k}=\langle y,\Psi_{j,k}\rangle\), then
$$
\|y\|_{H^{-1}}^2\asymp\sum_k k^{-2}\bigl(|c_{1,k}|^2+|c_{2,k}|^2\bigr).
\tag{2}
$$
Equation (1) also gives the free semigroup on these coordinates, with factor \(e^{-Tk^2}\) and shear \(c_{1,k}\mapsto c_{1,k}+T I_k c_{2,k}\). In particular the free adjoint maps \(H_0^1\) continuously into itself and is strongly continuous there, with the analogous dual statement on \(H^{-1}\).

For finite adjoint sums with coefficients \(a_{1,k},a_{2,k}\) in the unscaled basis (1), their observation at lag \(s\) is
$$
\gamma\sum_k k e^{-k^2s}\bigl(a_{2,k}+s I_k a_{1,k}\bigr).
\tag{3}
$$
For \(m=0,1\) and finite sequences \(d_{m,k}\), the scalar estimate
$$
\int_0^\infty\left|\sum_k d_{m,k}s^m e^{-k^2s}\right|^2\,ds
\le C_m\sum_k k^{-4m-1}|d_{m,k}|^2
\tag{4}
$$
follows by expanding the integral. The Gram entries before weighting are \((2m)!/(k^2+\ell^2)^{2m+1}\). Rescale by \(k^{2m+1/2}\ell^{2m+1/2}\). The resulting positive absolute entries are bounded by \((2m)!\sqrt{k\ell}/(k^2+\ell^2)\), since \(k^2\ell^2/(k^2+\ell^2)^2\le1\). The last matrix has bounded row and column sums by splitting at \(\ell=k\), as in the source's (75), so Schur's test gives (4).

In (3), (4) with \(d_{0,k}=\gamma k a_{2,k}\) and \(d_{1,k}=\gamma k I_k a_{1,k}\) bounds the observation norm squared by \(C\sum_k(k|a_{2,k}|^2+k^{-3}|I_k a_{1,k}|^2)\le C'\|z\|_{H_0^1}^2\). This proves \(L^2\) admissibility of the actual boundary observation and, by duality, boundedness of the time-\(T\) Dirichlet input map into \(H^{-1}\). The constant is uniform over finite observation times. Thus the dual input construction gives a continuous \(H^{-1}\) solution in time, by strong continuity of free evolution and the vanishing \(L^2\) norm of the input on short subintervals. The Green identity on smooth data gives the source's transposition solution with the stated Dirichlet input.

## 2. Exact moment criterion

Set \(v(s)=u(T-s)\). With \(M_{m,k}=\int_0^T v(s)s^m e^{-k^2s}\,ds\), (1)–(3) show that every null control must satisfy
$$
M_{0,k}=-\frac{e^{-Tk^2}}{\gamma k}\,c_{2,k},\qquad
M_{1,k}=-\frac{e^{-Tk^2}}{\gamma k}
  \left(\frac{c_{1,k}}{I_k}+T c_{2,k}\right)\quad\text{if }I_k\ne0 .
\tag{5}
$$
If \(I_k=0\), the first coordinate instead requires \(c_{1,k}=0\), with no constraint on \(M_{1,k}\). Completeness of (1) in \(H_0^1\) makes these conditions sufficient when the moments come from a single \(v\in L^2(0,T)\). The same argument applies to formal data whose free evolution at time \(T\) is in \(H^{-1}\), precisely the scale with weight \(e^{-2Tk^2}/k^2\) on \((c_1,c_2)\), since the shear is uniformly bounded with uniformly bounded inverse.

There is an exact check entirely in terms of the source's modal coordinates. For indices \(k\le N\), keep all degree-zero moments and the degree-one moments with \(I_k\ne0\). Form the target vector \(M^{(N)}\) from (5) in these indices and form the matrix
$$
G^{(N)}_{(m,k),(j,\ell)}
=\int_0^T s^{m+j}e^{-(k^2+\ell^2)s}\,ds .
\tag{6}
$$
Under the zero-coordinate conditions at vanishing \(I_k\), the exact squared minimum control norm is
$$
\|y\|_{\mathcal C^\partial_T}^2
=\sup_N (M^{(N)})^{T}(G^{(N)})^{-1}M^{(N)}.
\tag{7}
$$
Each matrix is positive definite by independence of the exponential polynomials on \((0,T)\). This independence follows by analyticity and, in increasing order of \(k\), taking \(s\) to positive infinity after multiplying by \(e^{k^2s}\). Finite constrained least norm in the span of the corresponding polynomials is the quadratic form in (7). If the supremum is finite, a weakly convergent subsequence of these finite least-norm controls preserves every prescribed moment. Lower semicontinuity gives a control of squared norm at most the supremum, and each finite minimum gives the reverse inequality.

## 3. Fixed-horizon spectral estimates

Define \(D_k=|c_{1,k}/I_k|^2+|c_{2,k}|^2\), interpreting the first term as zero if \(I_k=c_{1,k}=0\) and infinity if \(I_k=0\) and \(c_{1,k}\ne0\). With constants depending on the indicated fixed horizon and system, and a universal finite \(\kappa>0\) from the double-mode time family, one has
$$
c_T\sum_k k\,\frac{e^{-2Tk^2}}{k^2}D_k
\ \le\ \|y\|_{\mathcal C^\partial_T}^2\
\le C_T\sum_k e^{\kappa k}\frac{e^{-2Tk^2}}{k^2}D_k .
\tag{8}
$$
For the upper bound, use the biorthogonals \(q_{m,k}\) to \((s^m e^{-k^2s})_{m=0,1;\ k\ge1}\) in the source's (74). Their norm is at most \(C_Te^{Kk}\), with \(K\) independent of \(T\). The series \(v=\sum M_{m,k}q_{m,k}\), omitting the unconstrained entries, converges absolutely in \(L^2\) if the right side of (8) is finite. Indeed, take \(\kappa>2K\) and use Cauchy–Schwarz against the summable weight \(e^{-(\kappa-2K)k}\). The uniformly bounded shear between \(c_1/I_k,c_2\) and \(c_1/I_k+T c_2,c_2\) gives (8). Every retained moment equals its target by biorthogonality and continuity, so the \(L^2\) limit is an actual control.

For the lower bound, (4) and Cauchy–Schwarz applied to \(\int v\sum_{m,k}d_{m,k}s^m e^{-k^2s}\,ds\), with arbitrary finitely supported \(d\) on the constrained entries, yield the sharper estimate
$$
\|y\|_{\mathcal C^\partial_T}^2\ge
c\sum_k e^{-2Tk^2}\left(k^{-1}|c_{2,k}|^2+
       \mathbf 1_{I_k\ne0}\, k^3\left|\frac{c_{1,k}}{I_k}+Tc_{2,k}\right|^2\right).
\tag{9}
$$
In fact the dual weights of (4) are \(k^{4m+1}|M_{m,k}|^2\), which become (9) upon (5). Equation (9) implies the left side of (8) by the inverse shear and \(k^3\ge k^{-1}\). The shear stays inside the anisotropic stronger estimate (9).

Define \(V_\tau^\partial\) by the norm \(\sum_k e^{-2\tau k^2}k^{-2}D_k\) on its finite-norm data. For every \(T>0\) and \(\varepsilon>0\), (8) gives the continuous inclusions \(V_{T-\varepsilon}^\partial\hookrightarrow\mathcal C_T^\partial\hookrightarrow V_T^\partial\), as proposed in §4. Some data in the supplementary heat extrapolation scale may lack a state at time zero, but (5) and (7) still define their fixed-horizon cancellation because the terminal free state exists in \(H^{-1}\). On the actual \(H^{-1}\) space the characterization is the restriction of these same tests. The vanishing-\(I_k\) conditions are exact.

**Prior scope and source correction.** The earlier Ammar Khodja–Benabdallah–González-Burgos–de Teresa theorem gives the same boundary dynamics, its generalized eigenmodes and time moment equations, and the open-side threshold for the entire \(H^{-1}\) space. Equations (2), (4), and (7)–(9) address the fixed-horizon norms and individual spaces proposed in the 2026 source. In that source, Appendix A.1 (72) displays \(1/k^2\) in the multi-mode upper weight while its proof (75) gives \(1/k\). The \(1/k^2\) upper weight fails for degree zero and \(d_{0,k}=1\) on \(N\le k\le2N\): on \(0\le s\le (4N^2)^{-1}\) the integral is bounded below by a positive constant, while \(\sum_{k=N}^{2N}k^{-2}\to0\). Equation (4) uses the correct Schur weight and also tracks the separate degree-one scale. [2016 Theorem 1.1 and §3](https://idus.us.es/server/api/core/bitstreams/594baaa8-3c4e-4652-a2ce-6d8aa6a61143/content), [2026 Appendix A.1](https://arxiv.org/pdf/2610.14134v1#page=30).
