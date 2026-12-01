# Physical component critical times in a finite heat cascade

[Research question card](../../../problems/open-systems/physical-component-critical-times-in-a-finite-heat-cascade-a1dbd09c-20d.md)

## Original problem

Compare the adapted modal families with the physical component subspaces of the local finite upper triangular cascade. Determine the physical subspace critical times and decide whether a physical component can be assigned the corresponding adapted modal time.

Original N-component system, single localized L² distributed input, real bounded local upper triangular couplings, source block Fattorini-Hautus (43). Physical subspaces fix the allowed vector of components pointwise, including initial states supported only in the controlled equation; target the entire state zero.

[arXiv v1 §4 final sentence of Several directed coupling paths, p.27, §3.4 critical times (3),(51)–(53) and source Theorem 3.2](https://arxiv.org/pdf/2610.14134v1#page=27)

## Result

For every local finite upper triangular cascade in Lhachemi–Prieur–Trélat §3 satisfying the original block condition (43), the formula below gives the exact null-control time infimum of every physical component subspace $L^2(0,\pi;V)$, $V\subseteq\mathbb R^N$. The result applies to every fixed linear combination of the components and to the original single localized distributed input and entire-state zero target. An exact subspace comparison is also given. Already for two components, every nonzero physical component subspace can have the full positive critical time, even when the best adapted modal subspace has time zero. [Original §4 comparison question, p. 27](https://arxiv.org/pdf/2610.14134v1#page=27), [original §3.4 modal time definition](https://arxiv.org/pdf/2610.14134v1#page=19).

## Proof and verification

**Scope.** For every local finite upper triangular cascade in Lhachemi–Prieur–Trélat §3 satisfying the original block condition (43), the formula below gives the exact null-control time infimum of every physical component subspace \(L^2(0,\pi;V)\), \(V\subseteq\mathbb R^N\). The result applies to every fixed linear combination of the components and to the original single localized distributed input and entire-state zero target. An exact subspace comparison is also given. Already for two components, every nonzero physical component subspace can have the full positive critical time, even when the best adapted modal subspace has time zero. [Original §4 comparison question, p. 27](https://arxiv.org/pdf/2610.14134v1#page=27), [original §3.4 modal time definition](https://arxiv.org/pdf/2610.14134v1#page=19).

## 1. Restrict the coefficient analysis to the physical subspace

Let \(\Phi_k,\Psi_k:\mathbb R^N\to H=L^2(0,\pi;\mathbb R^N)\) be the dual block bases of source Lemma 3.1, so \(c_k=\Psi_k^*y\) in the expansion \(y=\sum_k\Phi_k c_k\). Let \(\Gamma_k=\mathcal O_k^*\mathcal O_k>0\) be its coefficient observation matrix. Denote by \(\Pi_V\) the physical orthogonal projection onto \(H_V=L^2(0,\pi;V)\), and put
$$
Q_{V,k}=\Psi_k^*\Pi_V\Psi_k,\qquad
r_{V,k}=\left\|\Gamma_k^{-1/2}Q_{V,k}\Gamma_k^{-1/2}\right\|^{1/2}.
\tag{1}
$$
The positive matrix in (1) is just \(M_{V,k}M_{V,k}^*\) where \(M_{V,k}=\Gamma_k^{-1/2}\Psi_k^*|_{H_V}\); hence \(r_{V,k}=\|M_{V,k}\|\). With the convention \(\log0=-\infty\), the critical time of \(H_V\) as defined in source (3) is
$$
T_V=\max\!\left(0,\ \limsup_{k\to\infty}\frac{\log r_{V,k}}{k^2}\right).
\tag{2}
$$
The proof even applies with \(H_V\) replaced by any closed subspace \(X\subset H\) and \(\Pi_V\) by its orthogonal projection.

To prove the sufficient direction, suppose \(T>T_V\). Choose \(T_V<t<T\). Then \(r_{V,k}\le C e^{tk^2}\) for all \(k\). Since \(\|\Gamma_k^{-1/2}c_k\|\le r_{V,k}\|y\|_H\) for \(y\in H_V\), the upper side of source (48) gives
$$
\|y\|_{\mathcal C_T}^2
\le C_T\|y\|_H^2\sum_k e^{-2(T-t)k^2+\kappa_Nk}.
$$
The series is finite, yielding continuous inclusion. If \(T<T_V\) and \(H_V\subset\mathcal C_T\) as sets, the inclusion is continuous by the closed graph theorem, since both spaces embed continuously in \(W_{-T}\). Apply the lower side of (48) to each individual term in the sum. Uniformly for unit \(y\in H_V\),
$$
c_T k e^{-2Tk^2}\|\Gamma_k^{-1/2}\Psi_k^*y\|^2\le C_T.
$$
Taking the supremum over unit \(y\) gives \(r_{V,k}\le C k^{-1/2}e^{Tk^2}\), contradicting \(T<T_V\). Thus even set inclusion fails strictly below (2). Zero or infinite \(T_V\) have the corresponding one-sided interpretation.

In the source's orthonormal singular coordinates \(\Gamma_kv_{i,k}=\mu_{i,k}^2v_{i,k}\), one can equivalently use
$$
\max_i\frac{\|\Pi_V\Psi_kv_{i,k}\|_H}{\mu_{i,k}}
\ \le r_{V,k}\ \le
\sqrt N \max_i\frac{\|\Pi_V\Psi_kv_{i,k}\|_H}{\mu_{i,k}}.
\tag{3}
$$
The lower bound uses a single row of \(M_{V,k}\), and the upper bound uses its Hilbert–Schmidt bound by the sum of its row norms squared. Since there are finitely many branches, (2) is the maximum over the branchwise **joint** limsups of the two factors in (3), along the same frequencies. This supplies the exact cost of viewing an adapted direction from a fixed physical component.

There is also an exact subspace comparison. For a set \(S\) of modal branch indices, let \(X_S\) be the closed sum of the adapted subspaces selected by those indices in (53). Uniqueness of the Riesz coordinates gives
$$
H_V\subseteq X_S\quad\Longleftrightarrow\quad
\Pi_V\Psi_kv_{i,k}=0\quad\text{for every }k,\ i\notin S .
\tag{4}
$$
The reverse inclusion \(X_S\subseteq H_V\) holds exactly when \((I-\Pi_V)\Phi_kv_{i,k}=0\) for every \(k\) and \(i\in S\), by density of the finite modal span. Together these characterize equality, also for any specified choice of eigenvectors when the modal labels have ties.

## 2. A positive full-system delay in the directly controlled physical component

Consider the source's two-component cascade (1), with a bounded coupling \(\beta\) satisfying \(\rho_k>0\) for every \(k\). In the basis of its Lemma 2.1,
$$
\Psi_{1,k}=(\phi_k,\theta_k),\qquad
\Psi_{2,k}=(0,\phi_k),\qquad
\Gamma_k=\operatorname{diag}(\rho_k^2,\alpha_k),\qquad
\alpha_k\asymp1.
$$
Its full critical time is \(T^\star=\limsup_k(-\log\rho_k)/k^2\), with the direct adapted branch generated by \(\Phi_{2,k}\) having time zero. We show that for any nonzero physical \(V\subseteq\mathbb R^2\), \(T_V=T^\star\).

If \(V\) contains a unit vector \(v=(v_1,v_2)\) with \(v_1\ne0\), then \(\|\Pi_V\Psi_{1,k}\|\ge\|v_1\phi_k+v_2\theta_k\|\ge |v_1|-C/k\), using source (12). By (3) the exponential order of the first row is \(T^\star\). Since the second observation coefficient is uniformly strong and every first-row projection is bounded above, (2) gives equality.

The remaining nonzero \(V\) is the directly controlled physical axis \(\operatorname{span}(0,1)\). If \(\beta\) is nonconstant, choose a positive integer \(j\) with \(\int_0^\pi \beta(x)\cos(jx)\,dx\ne0\), using completeness of the cosine system. The original generalized eigenvector equation (9), tested at mode \(k+j\), gives
$$
\langle\theta_k,\phi_{k+j}\rangle =
\frac{\int_0^\pi\beta(x)\bigl(\cos(jx)-\cos((2k+j)x)\bigr)\,dx}
{\pi((k+j)^2-k^2)} .
\tag{5}
$$
The multiple of \(\phi_k\) subtracted to form \(\theta_k\) makes zero contribution. Riemann–Lebesgue and the choice of \(j\) show that the absolute value in (5) is at least \(c/k\) for every sufficiently large \(k\). Therefore \(c/k\le\|\Pi_V\Psi_{1,k}\|=\|\theta_k\|\le C/k\), and this branch still gives \(T_V=T^\star\). If \(\beta\) is constant and admissible, it is nonzero, \(\theta_k=0\) and \(\rho_k=|\beta|\sqrt{\alpha_k}\), so the full and physical times are both zero.

For any specified \(T^\star>0\), the explicit disjoint support pair of intervals in the 2016 Theorem 7.3, repeated in the 2026 Example 2.14 and refined in #27193, has the required rank and full time. In this example the best adapted modal branch approaches the controlled physical axis at order \(1/k\) in its individual basis vectors by source (12), yet the whole physical axis has the prescribed positive delay. The source's time-zero adapted branch uses initial first-component correctors to cancel the first analyzed coordinate. A pure second-component initial state carries that coordinate through (5).

**Prior scope.** The source gives (48) for full modal coefficient data and interprets the ordered singular branches in (51)–(54). Earlier results compute the threshold for the full two-component energy space. Equations (1)–(4) restrict that analysis to an arbitrary fixed physical subspace, retain the same-index dependence between its geometric projection and the weak singular value, and give the exact strict-side threshold there. Equation (5) supplies the physical comparison for every nonconstant two-component local coefficient satisfying (43). The membership question at an exact critical time remains additional. [2016 exact full-space threshold](https://idus.us.es/items/b7ac87a7-9156-4a3b-8d46-117d6459934a).
