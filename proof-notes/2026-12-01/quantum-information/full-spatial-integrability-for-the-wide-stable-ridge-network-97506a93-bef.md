# Full spatial integrability for the wide stable ridge network

[Research question card](../../../problems/quantum-information/full-spatial-integrability-for-the-wide-stable-ridge-network-97506a93-bef.md)

## Original problem

Let U be a bounded domain in R^d with C-infinity boundary (an open interval if d=1), let alpha be in (d/(d+lambda),2), and let phi:R->R satisfy |phi(x)-phi(y)|<=c_phi|x-y|^lambda for |x-y|<1 and |phi(x)-phi(y)|<=c'_phi|x-y|^beta for |x-y|>=1, for lambda in (0,1], beta in [0,1), and finite c_phi,c'_phi. For the alpha-stable finite-dimensional limit f^{infinity} of the shallow networks f^H(x)=H^{-1/alpha} sum_{i=1}^H v_i phi(u_i^T x+a_i)+b, whose weights and biases are independent symmetric alpha-stable variables, fix s in (0,lambda). Theorem 1.1 gives a version of f^{infinity} with sample functions in W^{s,p}(U)={f: ||f||_{L^p(U)}+(integral_{U x U}|f(x)-f(y)|^p/|x-y|^{sp+d} dx dy)^{1/p}<infinity} for every p in (d/(d+lambda),alpha) satisfying p>d/(d+s). What is the maximal range of p>d/(d+s) for which f^{infinity} has such a W^{s,p}(U)-valued version: is the restriction p<alpha necessary for a fixed s, or can it be extended beyond alpha (while, in general, not beyond the anticipated constraint ps<=alpha lambda)?

[Section 1.3, Remark 1.4(ii)](https://arxiv.org/abs/2407.03909)

## Result

Under every hypothesis of Theorem 1.1, one continuous version of the original shallow limit on the domain closure belongs almost surely to $C^\eta$ for every $0<\eta<\lambda$, hence to the original $W^{s,p}$ for every $0<s<\lambda$ and every finite $p>d/(d+s)$, without an upper restriction on $p$ or $ps$. The integral expression (3) holds even for $0<p\le d/(d+s)$ on those continuous functions. The width-$H$ laws also converge in $W^{s,p}$ throughout this range. In particular, $d=\alpha=\lambda=1$ gives locally Hölder-continuous Cauchy-network paths of every exponent less than 1. All integrability exponents here are spatial.

## Proof and verification

**Source and scope.** Tomás Soto, *Wide stable neural networks: Sample regularity, functional convergence and Bayesian inverse problems*, arXiv:2407.03909v2, §1.3 Remark 1.4(ii), with original Theorem 1.1, (1), (2), and (3). [Exact original](https://arxiv.org/html/2407.03909v2#S1.SS3). Inverse Problems and Imaging 19 (2025), 1191–1216, [DOI 10.3934/ipi.2025012](https://www.aimsciences.org/article/doi/10.3934/ipi.2025012). The publisher page establishes bibliographic identity. The exact wording is from arXiv v2.

**Scope.** Under every hypothesis of Theorem 1.1, one continuous version of the original shallow limit on the domain closure belongs almost surely to \(C^\eta\) for every \(0<\eta<\lambda\), hence to the original \(W^{s,p}\) for every \(0<s<\lambda\) and every finite \(p>d/(d+s)\), without an upper restriction on \(p\) or \(ps\). The integral expression (3) holds even for \(0<p\le d/(d+s)\) on those continuous functions. The width-\(H\) laws also converge in \(W^{s,p}\) throughout this range. In particular, \(d=\alpha=\lambda=1\) gives locally Hölder-continuous Cauchy-network paths of every exponent less than 1. All integrability exponents here are spatial.

## 1. A common norm for one random feature

Write \(z=(u,a)\sim\mu\) for the original hidden parameters, \(F_z(x)=\varphi(u^\top x+a)\), and \(U\) for the original domain. Take \(0<\theta<\lambda\) and let \(\gamma=\max(\beta,\theta)<1\). The activation conditions imply
\[
 \|F_z\|_{C^\theta(\overline U)}\le
 C_{U,\varphi,\theta}\big(1+|a|^\beta+(1+\|u\|)^\gamma\big).                 \tag{A}
\]
For \(\beta=0\) replace \(|a|^\beta\) by 1. Indeed, for \(w=|u^\top(x-y)|<1\), the increment is at most \(Cw^\lambda\le Cw^\theta\). For \(w\ge1,\ \beta\le\theta\), use \(w^\beta\le w^\theta\). For \(w\ge1,\ \beta>\theta\), use \(w^\beta\le\|u\|^\beta |x-y|^\theta\max(1,\operatorname{diam}U)^{\beta-\theta}\). The supremum is bounded using \(|\varphi(v)|\le C(1+|v|^\beta)\). The \(\alpha\)-power of the right side of (A) is integrable under \(\mu\) since every stable coordinate has finite moments of orders \(\alpha\beta,\alpha\gamma<\alpha\).

Fix \(0<\eta<\lambda\). Choose \(\eta<r<\theta<\lambda\) and \(P\ge2\) finite with \(\kappa=r-d/P>\eta\). Use \(B=W^{r,P}(U)\) with the \(P\)-sum of the two norm terms. It is isometric to a closed subspace of \(L^P(U\sqcup U^2)\) under
\[
 Jf=\left(f(x),\,\frac{f(x)-f(y)}{|x-y|^{r+d/P}}\right).
\]
Closedness follows by taking almost-everywhere convergent subsequences in both component spaces and identifying the second limit by the first. The near-diagonal integral of \(|x-y|^{(\theta-r)P-d}\) is finite. Thus
\[
 M:=\int \|F_z\|_B^\alpha\,\mu(dz)<\infty.                                 \tag{B}
\]
The map \(z\mapsto F_z\) is continuous in \(B\): for converging parameters, (A) is a uniform envelope and dominated convergence applies in both components. Every \(B\) class has a unique representative in \(C^\kappa(\overline U)\) with bounded embedding, by Di Nezza–Palatucci–Valdinoci, *Hitchhiker's guide to the fractional Sobolev spaces*, [Theorem 8.2](https://arxiv.org/abs/1104.4345), since \(rP>d\) and a bounded smooth domain (or interval) has the required uniform interior density. Point evaluations are bounded linear functionals on \(B\).

## 2. A stable random element on the common norm

For any feature distribution \(\rho\) with \(M_\rho=\int\|F_z\|_B^\alpha d\rho<\infty\), take \(S_\rho=0\) if \(\sigma_v^\alpha M_\rho=0\). Otherwise define
\[
 \nu(dz)=M_\rho^{-1}\|F_z\|_B^\alpha\rho(dz),\qquad
 g_z=F_z/\|F_z\|_B,\qquad
 K_\alpha=\alpha\int_0^\infty(1-\cos v)v^{-1-\alpha}\,dv,\qquad
 c^\alpha=\sigma_v^\alpha M_\rho/K_\alpha .
\]
The constant \(K_\alpha\) is finite and positive for \(0<\alpha<2\). Give rate-one Poisson arrivals \(t_j\) independent marks \(z_j\sim\nu\) and symmetric signs \(\epsilon_j\). For a finite family \(h_j\in B\), scalar Khintchine under the \(L^P\) integral and the triangle inequality in \(L^{P/2}\) give
\[
 \left(\mathbb E_\epsilon\left\|\sum_j\epsilon_jh_j\right\|_B^P\right)^{2/P}
 \le C_P\left\|\sum_j|Jh_j|^2\right\|_{P/2}
 \le C_P\sum_j\|h_j\|_B^2.                                                \tag{C}
\]
Conditionally on the arrivals and unsigned marks, the squared norms of \(ct_j^{-1/\alpha}g_{z_j}\) are summable almost surely since \(t_j/j\to1\). Conditional Markov bounds using (C) and dominated convergence over the arrivals and unsigned marks show that the sums up to time \(T\) are Cauchy in probability as \(T\to\infty\). Completeness of \(B\) gives a measurable \(B\)-valued probability limit \(S_\rho\).

For any \(\ell\in B^*\), the Poisson exponential formula for the time-truncated sum and passage to the limit give
\[
 \begin{split}
 \mathbb E e^{i\ell(S_\rho)}
 &=\exp\!\left[-\int_0^\infty\int
        \big(1-\cos(ct^{-1/\alpha}\ell(g_z))\big)\,\nu(dz)\,dt\right]\\
 &=\exp\!\left[-\sigma_v^\alpha\int|\ell(F_z)|^\alpha\,\rho(dz)\right].       \tag{D}
 \end{split}
\]
The second equality follows by substituting \(v=|c\ell(g_z)|t^{-1/\alpha}\), with value zero at marks where \(\ell(g_z)=0\). Boundedness of \(\ell\) and \(M_\rho<\infty\) give a finite exponent.

For \(\ell(f)=\sum_{k=1}^m a_k f(x_k)\), conditioning the original width-\(H\) network on its hidden parameters gives the exact characteristic function
\[
 \exp\!\left(-\sigma_b^\alpha\left|\sum_k a_k\right|^\alpha\right)
 \exp\!\left(-\frac{\sigma_v^\alpha}{H}
                    \sum_{i=1}^H|\ell(F_{z_i})|^\alpha\right).
\]
The law of large numbers and bounded convergence identify the finite-dimensional limit as \(S_\mu+b\), with \(b\) independent with the original stable bias law. This identifies (2) on \(U\) and supplies its continuous law on \(\overline U\).

## 3. Simultaneous return to the source exponents

For a sequence of exponents increasing to \(\lambda\), the above constructions give the same law on \(C(\overline U)\): evaluations on a countable dense subset of \(U\) generate its Borel sigma field and their joint laws agree. For each exponent the event that the Hölder seminorm is finite is Borel since the supremum can be taken over pairs in that dense subset. Their countable intersection gives a single continuous law with all \(0<\eta<\lambda\) almost surely. To obtain a modification of a specified realization, restrict it to the same dense set and extend continuously almost surely using this common law. At each fixed \(x\in U\), dense-set points tending to \(x\) have process values converging in probability to the original value by the identified continuous finite-dimensional law. The extension therefore agrees with the original value almost surely. The same argument on increasing bounded balls, with one countable dense subset and consistency on overlaps, gives local regularity on \(\mathbb R^d\).

For each of these paths and \(0<s<\lambda\), take \(s<\eta<\lambda\). The integrand in (3) is bounded by \([f]_{C^\eta}^p|x-y|^{(\eta-s)p-d}\), which integrates for each finite \(p>0\). The \(L^p\) term is finite by boundedness. Choosing \(p>\max(\alpha\lambda/s,d/(d+s))\) settles the proposed restriction on the permissible range. This also establishes the local Hölder conclusion in the Cauchy case of Remark 1.4(ii).

## 4. Functional convergence at the extended exponents

Jumps of \(S_\rho\) with norm \(>R\) occur with probability at most \(c^\alpha R^{-\alpha}\), the expected Poisson count for \(0<t<(c/R)^\alpha\). For the remaining jumps, (C), Jensen's inequality, and integration against the unit intensity give
\[
 \mathbb E\|S_\rho^{\le R}\|_B^2
  \le C_P\int_{(c/R)^\alpha}^\infty c^2 t^{-2/\alpha}\,dt
  =C_P\frac{\alpha}{2-\alpha} c^\alpha R^{2-\alpha}.
\]
The bound passes from finite-time sums to their probability limit by Fatou along a subsequence. Markov and the probability bound for large jumps give
\(\Pr(\|S_\rho\|_B>R)\le C_{\alpha,P}\sigma_v^\alpha M_\rho R^{-\alpha}\).
Conditionally on the hidden parameters, \(S_{\rho_H}+b\) for \(\rho_H=H^{-1}\sum_i\delta_{z_i}\) has the same \(B\)-law as the original network: (D) gives equality of all finite joint evaluations on a countable dense set. Those evaluations generate the \(B\) Borel sigma field since their map into \(\mathbb R^{\mathbb N}\) is Borel injective on a separable Banach space. Now \(\mathbb E M_{\rho_H}=M\), and \(\|b\|_B=|U|^{1/P}|b|\), so the \(B\) norms of the finite-width networks are uniformly tight.

Fix \(s,p\) and choose \(\kappa>s\) in §1. A bounded \(B\) set has compact closure in \(C(\overline U)\times W^{s,p}(U)\) under the diagonal representative map. Arzelà–Ascoli gives uniform convergence along a subsequence with a uniform \(C^\kappa\) bound. Interpolating the uniform and \(C^\kappa\) norms gives convergence in \(C^\xi\) for \(s<\xi<\kappa\), hence in \(W^{s,p}\) by the difference estimate in §3. For \(p<1\), the metric is the sum of the \(p\)-powers of the \(L^p\) and difference norms, complete and separable by the same closed embedding argument as in §1. For \(p\ge1\) use the ordinary norm metric. The graph is closed in the product since uniform convergence implies \(L^p\) convergence and the \(W^{s,p}\) metric includes \(L^p\). The compact closures yield joint tightness. Every subsequential weak limit is supported on the graph and has the continuous law already identified by point evaluations. The graph is Borel with Borel injective first projection, so the joint law is unique. This gives the asserted weak convergence in \(W^{s,p}\).

## 5. Exact prior coverage and reusable step

The strongest relevant general precedent identified is Samorodnitsky, *Integrability of sample paths of some stable processes*, PMS 13(2), 191–204, [§3, Theorem 3.3 and (3.9)](https://www.math.uni.wroc.pl/~pms/files/13.2/Article/13.2.2.pdf#page=7). For a supplied spectral representation it provides a mixed feature-norm criterion for \(p>\alpha\). After building the Gagliardo feature, it can replace §2 at large \(P\). The model-specific inequality (A) establishes that spectral-norm criterion and leads to the continuous version and all original exponents. The empirical bound gives the extended functional convergence. Soto's Remarks 1.3(v) and 2.2(iv) give an earlier 1D path regime \(\alpha\lambda>1\). The 2026 Soto coauthored arXiv:2602.07856v1 addresses inhomogeneous priors from pseudodifferential operators, a different process. Exact-title, author-page, forward preprint and GitHub/Lean searches did not locate a full applied answer to Remark 1.4(ii).

Reusable step: a finite \(\alpha\)-moment of the joint feature in an \(L^P\)-embeddable space with \(P\ge2\) gives a stable random element valued in that space. The same \(\alpha\)-moment bounds norm tails for the empirical mixtures. Returning to a target process requires identifying the evaluations and paying the chosen function-space embeddings.
