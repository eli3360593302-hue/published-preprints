# Pointwise spectral Silverman–Meadows rank suffices for null controllability

[Research question card](../../../problems/open-systems/pointwise-spectral-silverman-meadows-rank-suffices-for-null-controllability-adbe6d7e-add.md)

## Original problem

Does pointwise spectral Silverman-Meadows condition (2.65) alone imply null controllability for the smooth time-dependent coupled heat system (2.1), without Assumption 2.1?

Keep arbitrary bounded connected smooth Dirichlet domain, arbitrary finite n,m, prescribed nonempty open possibly different subdomains for each control, smooth real A,D,B with coercive and potentially nonsymmetric D, a common point tbar anywhere in [0,T], all Dirichlet eigenmodes and pointwise rank order possibly dependent on the mode.

[arXiv v2 p.5 Remark 2.3, Assumption 2.2 at p.16, (2.1)-(2.4). Remark 2.10 example p.17 is a directly covered test.](https://arxiv.org/pdf/2611.12336v2#page=5)

## Result

Pointwise spectral Silverman–Meadows rank suffices for null controllability.

For the full smooth system (2.1)–(2.4) of Agbo Bidi, Liard and Lissy, Assumption 2.2 alone implies null controllability at $T$. This holds for arbitrary initial data in $L^2(\Omega)^n$, potentially non-diagonalizable $D(t)$, and the prescribed, possibly distinct, nonempty open control sets $\omega_i$. It includes $\bar t=0,T$. The example in Remark 2.10 is null-controllable as a consequence. [Original v2 Remark 2.3, p. 5](https://arxiv.org/pdf/2611.12336v2#page=5), [Assumption 2.2 and the example, pp. 16–17](https://arxiv.org/pdf/2611.12336v2#page=16).

## Proof and verification

**Scope.** For the full smooth system (2.1)–(2.4) of Agbo Bidi, Liard and Lissy, Assumption 2.2 alone implies null controllability at \(T\). This holds for arbitrary initial data in \(L^2(\Omega)^n\), potentially non-diagonalizable \(D(t)\), and the prescribed, possibly distinct, nonempty open control sets \(\omega_i\). It includes \(\bar t=0,T\). The example in Remark 2.10 is null-controllable as a consequence. [Original v2 Remark 2.3, p. 5](https://arxiv.org/pdf/2611.12336v2#page=5), [Assumption 2.2 and the example, pp. 16–17](https://arxiv.org/pdf/2611.12336v2#page=16).

## 1. Two chronological windows with disjoint exceptional modes

Fix the source's real orthonormal Dirichlet Laplace basis \((e_k)\) with eigenvalues \(\lambda_k\), including all copies of any repeated eigenvalue. For each \(k\), the forward modal matrix is \(A_{\lambda_k}(t)=A(t)-\lambda_kD(t)\). By the source's Lemma 2.9, Assumption 2.2 supplies a single finite order \(p\) such that
$$
P_p(\lambda_k,\bar t)>0\quad\text{for every }k,\qquad
P_p(\lambda,t)=\det\bigl(\mathcal K_{\lambda,p}(t)\mathcal K_{\lambda,p}(t)^T\bigr).
\tag{1}
$$
Write \(P_p(\lambda,t)=\sum_{j=0}^{2pn}a_j(t)\lambda^j\). Each coefficient is smooth and \(P_p\ge0\) for all real \(\lambda\).

Choose a relative neighborhood \(V\) of \(\bar t\) in \([0,T]\) on which \(P_p(\lambda_1,t)>0\). In every open interval \(J\subset V\cap(0,T)\) there is a closed positive-length subinterval \(I\Subset J\) and a finite set \(F_I\) of mode indices such that
$$
\inf_{t\in I,\ k\notin F_I} P_p(\lambda_k,t)>0.
\tag{2}
$$
Indeed, take the largest \(j\) for which \(a_j\) is somewhere nonzero on \(J\). This coefficient is nonnegative on \(J\), since it can be obtained as the limit of \(\lambda^{-j}P_p(\lambda,t)\) at positive infinity. Choose \(I\) on which it is uniformly positive. Boundedness of the lower coefficients gives a uniform positive bound for all sufficiently large \(\lambda\). The remaining indices form a finite set. Whenever \(J\) is within a neighborhood where (1) continues to hold for a previously specified finite set \(F\), its indices can be omitted from \(F_I\), by compactness of \(I\).

Select two intervals \(I_1<I_2\) with (2) such that \(F_1\cap F_2=\varnothing\). If \(\bar t>0\), select \(I_1\) to the left of \(\bar t\) within \(V\). For the finitely many modes in \(F_1\), (1) stays positive in some neighborhood of \(\bar t\). Choose \(I_2\) within that neighborhood, strictly between \(I_1\) and \(\bar t\), and take \(F_2\) disjoint from \(F_1\). If \(\bar t=0\), select \(I_2\) first within \(V\cap(0,T)\). Choose \(I_1\) between \(0\) and \(I_2\), close enough to \(0\) that all modes in \(F_2\) are positive there. Thus all modes in \(F_2\) have full rank in \(I_1\), and (2) holds on \(I_2\) for every mode outside \(F_2\). The same selection works with repeated spatial eigenvalues since the cutoff in \(\lambda\) has finitely many basis elements.

## 2. Exact cancellation on the first window

Set \(F=F_2\). On \(I_1=[a_1,b_1]\), each modal system in \(F\) is completely controllable by \(m\) scalar control components by the finite-dimensional Silverman–Meadows criterion used in the source after Lemma 2.9. Write the chosen controls as \(u_{i,k}\in L^2(I_1)\), \(k\in F\), so that these modes reach zero at \(b_1\). This finite set of input functions is simultaneously realized on the prescribed supports.

For each \(i\), the restrictions \(e_k|_{\omega_i}\), \(k\in F\), are linearly independent by the source's scalar spectral inequality (2.52) at a cutoff containing \(F\). Invert their finite Gram matrix to obtain \(h_{i,k}\in L^2(\omega_i)\) satisfying
$$
\int_{\omega_i}h_{i,k}e_\ell=\mathbf 1_{k=\ell},\qquad k,\ell\in F.
$$
Take \(U_i(t,x)=\sum_{k\in F}u_{i,k}(t)h_{i,k}(x)\) on \(\omega_i\) and extend it by zero. Its \(F\)-moments equal the requested ones. All coefficients of the PDE depend only on time, so its other modes evolve independently and need no constraint at this stage. With zero control between windows, \(Y(a_2)\) lies in
$$
H_F=\{Y\in L^2(\Omega)^n:\langle Y,e_k\rangle=0\text{ for all }k\in F\}
$$
at the beginning \(a_2\) of \(I_2\). Empty \(F\) requires zero first-window control.

## 3. Localized control preserving those zero modes

On \(I_2\) use inputs in the closed product space \(\mathcal U_F=\prod_i X_i\), where
$$
X_i=\left(\operatorname{span}\{e_k|_{\omega_i}:k\in F\}\right)^\perp
\subset L^2(\omega_i).
$$
All such controls preserve \(H_F\). Let \(Q_i\) denote the orthogonal projection in \(L^2(\omega_i)\) onto \(X_i\). The adjoint output in this space is \(\bigl(Q_i((B(t)^T Z)_i|_{\omega_i})\bigr)_i\), with the same time reversal as in the source if \(Z\) is written forward. Its norm is at most \(\sup_t\|B(t)\|\|Z\|_{L^2(\Omega)^n}\).

Let \(\Lambda\) exceed the eigenvalues of indices in \(F\), and let \(f\) be a finite sum of modes with \(\lambda_k\le\Lambda\) and \(k\notin F\). For every \(g\in\operatorname{span}\{e_k:k\in F\}\), global orthogonality and (2.52) give
$$
\|f\|^2\le\|f+g\|^2\le C_i e^{c_i\sqrt{\Lambda}}\|(f+g)|_{\omega_i}\|^2 .
$$
Taking the infimum in \(g\) yields the precise projected spectral inequality
$$
\|f\|^2\le C_i e^{c_i\sqrt{\Lambda}}\|Q_i(f|_{\omega_i})\|^2.
\tag{3}
$$
The removed finite modes therefore cost no change in the high-frequency exponent.

For clarity, the time step returning (3) to exact null control is given next. Reverse time within \(I_2\), so each adjoint mode follows \(Z_k'=\widetilde A_{\lambda_k}^T Z_k\). The proof of the source's Lemma 2.7, specifically (2.31)–(2.44), uses the uniform lower bound on \(P_p(\lambda_k,t)\) for the modes to which that proof is applied. Equation (2) supplies exactly this bound for every \(k\notin F\). The recursion for the right inverse of the modal Gram matrix and its derivatives is unchanged, so over each subinterval of length \(h\) in the reversed window that proof gives
$$
\|Z_k(c+h)\|^2\le C h^{-b}(1+\lambda_k)^{M}
\int_c^{c+h}\|\widetilde B(t)^T Z_k(t)\|^2\,dt,\qquad k\notin F,
\tag{4}
$$
for fixed finite \(b,M,C\), uniformly in \(k,c\) and small \(h>0\). The constants may depend on \(I_2\) and the given system. On the same window, coercivity gives
$$
\|Z_{>\Lambda}(t)\|^2\le e^{2M_A(t-c)-2\alpha\Lambda(t-c)}\|Z(c)\|^2,\qquad
M_A=\sup_{I_2}\|A(t)\|.
\tag{5}
$$

Sum (4) over the retained modes with \(\lambda_k\le\Lambda\) on the last half of \([c,c+h]\), and apply (3) to each of its \(m\) outputs at each time. Writing \(\mathcal C_F(t)\) for the projected output, use
$$
\|\mathcal C_F Z_{\le\Lambda}\|^2\le
2\|\mathcal C_F Z\|^2+2\|\mathcal C_F Z_{>\Lambda}\|^2 .
$$
Equation (5) bounds the last term over that half-interval by a constant times \(e^{-\alpha\Lambda h}\|Z(c)\|^2\); it also bounds the terminal high-mode norm. For \(h\le1\) the result is
$$
\|Z(c+h)\|^2
\le C h^{-b}(1+\Lambda)^M e^{C\sqrt{\Lambda}}
\left(\int_c^{c+h}\|\mathcal C_F(t)Z(t)\|^2dt+
       e^{-\alpha\Lambda h}\|Z(c)\|^2\right),
\tag{6}
$$
after enlarging the constants. Put \(\Lambda=\Lambda_F+L/h^2\) with fixed \(\Lambda_F\) exceeding every removed eigenvalue. For \(L\) large enough and \(h\) sufficiently small, (6) has respective coefficients \(e^{K/h}\) and \(e^{-\eta/h}\), with \(K=O(\sqrt L)+1\) and \(\eta=\alpha L-K>0\).

Choose \(q\in(0,1)\) so \(K(q^{-1}-1)\le\eta\). Multiplying (6) in this form by \(e^{-K/h}\), then summing on successive backwards intervals of lengths \(h,qh,q^2h,\ldots\), telescopes the weighted norms. These intervals can be placed adjacent to the terminal time \(b\) of the reversed window by taking \(h/(1-q)\le |I_2|\). The boundary term at the accumulating time tends to zero, since \(Z\) is continuous in \(L^2\) and \(e^{-K/(q^jh)}\to0\). This proves
$$
\|Z(b)\|^2\le C'\int_{\text{reversed }I_2}\|\mathcal C_F(t)Z(t)\|^2\,dt
$$
on \(H_F\). All spectral cuts act on a common orthonormal basis, and the displayed energy estimates apply to general adjoint data by strong continuity and bounded observation.

By Hilbert space control–observation duality on \(H_F\), any \(Y(a_2)\in H_F\) can be driven to zero at the end of \(I_2\) by controls in \(L^2(I_2;\mathcal U_F)\). Their zero extensions have the original supports and preserve the zero \(F\)-modes. The zero solution persists to \(T\) with zero input. This returns exactly the original null-controllability claim.

**Prior scope.** The cited source already proves (4) under a rank condition uniform over all modes on one window, and its Remark 2.10 shows such a window need not exist. Earlier common-diffusion or constant-matrix criteria in the references impose different matrix restrictions. The additional steps here are the chronological finite-exception construction, the exact first-window modal cancelation on each original support, and (3) on the orthogonally constrained second-window actuator space. Those steps retain the original time, supports and matrix class.
