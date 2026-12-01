# Error of the left-endpoint impulse approximation for a moving heat actuator

[Research question card](../../../problems/open-systems/error-of-the-left-endpoint-impulse-approximation-for-a-moving-heat-actuator-42f7b793-88b.md)

## Original problem

Can the original impulse approximation error estimates for periodic optimal heat tracking extend to time-dependent actuator domains with left endpoint frozen masks, in particular to a continuously moving domain as proposed by the authors?

Original heat PDE with homogeneous Dirichlet and periodic end condition, same quadratic tracking and L2 reference, original impulse times jT/n capturing omega(jT/n) and reconstruction by dividing impulse by T/n on the next cell. Continuity of the domain is the positive case singled out. It is sufficient to refute the proposed joint extension on one fixed continuously moving interval.

[Trélat–Wang–Zhang, SICON 54(5) 2787–2819, §1.4 headed Time-varying control domains and optimal design (journal p.2795, PDF p.9); arXiv:1509.05932v1 pp.6,8. Same Eq.(1.18) reconstruction and Eq.(1.19) control estimate.](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=9)

## Result

For the periodic heat tracking problem and the left-endpoint moving-mask impulse discretization in Trélat–Wang–Zhang §1.4, continuity of the actuator domain does not preserve their control error exponent. One fixed continuous family of intervals and one fixed tracking reference violate every algebraic $L^2$ control error rate. Arbitrary measurable motion can even defeat convergence. For general bounded smooth spatial domains, continuity of the actuator in measure still implies uniform-in-reference convergence of the controls and states. The estimate below gives its dependence on the modulus of motion and recovers the original algebraic orders under an explicit quantitative hypothesis.

## Proof and verification

**Scope.** For the periodic heat tracking problem and the left-endpoint moving-mask impulse discretization in Trélat–Wang–Zhang §1.4, continuity of the actuator domain does not preserve their control error exponent. One fixed continuous family of intervals and one fixed tracking reference violate every algebraic \(L^2\) control error rate. Arbitrary measurable motion can even defeat convergence. For general bounded smooth spatial domains, continuity of the actuator in measure still implies uniform-in-reference convergence of the controls and states. The estimate below gives its dependence on the modulus of motion and recovers the original algebraic orders under an explicit quantitative hypothesis.

**Source.** Trélat–Wang–Zhang, *Impulse and Sampled-Data Optimal Control of Heat Equations, and Error Estimates*, [SICON 54(5), 2787–2819, §1.4 p. 2795](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=9). The paragraph headed “Time-varying control domains and optimal design” explicitly asks about extending the estimates and stipulates the mask \(\omega(\tau_{i-1})\) at the left impulse. It singles out continuity as the promising case. The original \(O(h^{1/2})\) control estimate is (1.19), with reconstruction (1.18). The state and value estimates are (1.21) and (1.20). [Theorem 1](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=6).

## 1. One continuous motion with no algebraic control error rate

Take \(T=1\) and \(\Omega=(0,1)\). Let \(G\) denote the zero-Dirichlet heat solution operator for periodic time, so \(G=(\partial_t-\Delta)^{-1}\) on periodic \(L^2((0,1)\times\Omega)\). Write \(M(t)f=\mathbf1_{\omega(t)}f\). The continuous cost is
$$
\frac12\|G M u-y_d\|_2^2+\frac12\|u\|_2^2 .
$$
Take \(\phi(x)=\sin(\pi x)\), independent of time. For any measurable moving set define
$$
u_* = M\phi,\qquad y_*=G u_*,\qquad y_d=y_*+\pi^2\phi. \tag{1}
$$
The adjoint solves \((-\partial_t-\Delta)G^*=I\) with the same periodic and spatial conditions. Thus \(G^*(y_d-y_*)=\phi\) and \(M G^*(y_d-y_*)=u_*\). This is the first-order equation for the strictly convex cost and proves that \(u_*\) is its unique minimizer. The target is fixed once the actuator is chosen and lies in the original \(L^2\) space. In particular the continuous control has a uniformly positive amplitude on any compact interior interval while it is active.

Let \(g(s)=2\,\operatorname{dist}(s,\mathbb Z)\), the periodic triangular wave with values in \([0,1]\). Put \(N_m=2^{2^{m+1}}\), \(b_m=2^{-m-3}\) for \(m\ge1\), and set
$$
a(t)=\frac12+\sum_{m\ge1}b_m g(N_m t),\qquad
\omega(t)=(1/4,a(t)).
$$
The convergence is uniform, \(1/2\le a\le5/8\), and \(a(0)=a(1)=1/2\). The family is continuous in Hausdorff distance on closures and in measure, and all domains are nonempty intervals compactly inside \(\Omega\).

On the mesh \(n=N_m\) write \(s=\lfloor N_mt\rfloor/N_m\). Since \(N_m\) divides \(N_\ell\) for \(\ell\ge m\), the latter waves vanish at \(s\) and are nonnegative at \(t\). The variation contributed by the lower frequencies admits the uniform bound
$$
\left|\sum_{\ell<m} b_\ell(g(N_\ell t)-g(N_\ell s))\right|
\le\frac{2\sum_{\ell<m}b_\ell N_\ell}{N_m}
\le\frac{1}{4N_{m-1}}\le\frac{b_m}{4}\quad (m\ge3).
$$
For half of each cell \(g(N_mt)\ge1/2\). During this portion \(a(t)-a(s)\ge b_m/4\). Every reconstructed optimal impulse control \(u^*_n(t)\) vanishes outside \(\omega(s)\), including the original zero first-cell control. Indeed, projecting any executed impulse onto its sampled actuator leaves the state fixed and reduces the cost unless the impulse already lies in that range. Accordingly, independently of the impulse optimization, on the unsampled strip \(a(s)<x<a(t)\) one has \(u_n^*(t,x)=0\) and \(u_*(t,x)=\phi(x)\ge c=\min_{[1/2,5/8]}\phi>0\). Consequently
$$
\|u_*-u^*_{N_m}\|_2^2\ge \frac{c^2 b_m}{8}. \tag{2}
$$
For every \(\alpha>0\) one has \(N_m^\alpha \sqrt{b_m}\to\infty\). This excludes (1.19) and every positive power of the mesh for the same fixed reference and same fixed motion. A constant depending on the entire actuator path cannot fix the rate. The conjunction of original estimates thus has a negative answer under mere continuity.

The same obstruction works in each dimension \(d\ge2\): take \(\Omega\) to be a ball containing the cube \([-1,1]^d\) in its interior, use \((1/4,a(t))\times(-1/2,1/2)^{d-1}\) as the actuator, and take a time-independent \(\phi\in C^\infty_c(\Omega)\) equal to 1 on the cube. Set \(y_d=y_*-\Delta\phi\) in (1). The periodic adjoint and the support estimate still hold, with the transverse section having measure 1.

Without continuity, take \(\omega(t)=(1/4,1/2)\) at all rational times and \(\omega(t)=(1/4,5/8)\) at irrational times. Every left sampling grid sees the small interval and the continuous optimizer built from (1) acts on the larger interval almost everywhere. The same support comparison gives an error bounded below uniformly in \(n\). This uses nonempty open actuators even at the exceptional times.

## 2. A quantitative bound using the actual moving mask

Now let \(T>0\), let \(\Omega\subset\mathbb R^d\) be a bounded smooth domain as in the source, and assume the moving actuator is continuous in measure. Define
$$
\delta(h)=\sup_{\substack{s,t\in[0,T]\\|s-t|\le h}}
             |\omega(s)\mathbin{\triangle}\omega(t)|,\qquad h=T/n.
$$
Then for \(u_*\) the continuous minimizer, \(u_n^*\) the original reconstructed impulse minimizer, and \(y_*,y_n^*\) their actual state trajectories,
$$
\begin{split}
\|u_n^*-u_*\|_{L^2_tL^2_x}+\|y_n^*-y_*\|_{L^\infty_tL^2_x}
  &\le C\bigl(\sqrt h+\delta(h)^\sigma\bigr)\|y_d\|_{L^2_tL^2_x},\\
|J_n^*-J^*|
  &\le C\bigl(\sqrt h+\delta(h)^\sigma\bigr)\|y_d\|_{L^2_tL^2_x}^2. \tag{3}
\end{split}
$$
Here \(\sigma=1/2\) in dimensions \(d\le3\), any fixed \(\sigma<1/2\) with \(\sigma>0\) in \(d=4\), and \(\sigma=2/d\) in \(d\ge5\). Constants depend on \(T,\Omega,\sigma\) only. Thus \(\delta(h)\to0\) yields the stated convergence. For instance, in dimensions \(d\le3\) a Lipschitz motion in symmetric-difference measure retains the original orders. This hypothesis specifies how far the moving actuator can differ from the sampled actuator inside a cell.

**Impulse state operator.** Set \(L=-\Delta_D\) on \(L^2(\Omega)\), with first eigenvalue \(\lambda_1>0\). On the time circle, the kernel of \(G=(\partial_t+L)^{-1}\) is
$$
\mathcal K(s)=e^{-sL}(I-e^{-TL})^{-1},\quad 0<s<T,
$$
periodically extended in the lag variable. It satisfies \(\|\mathcal K(s)\|\le C\) and \(\|\mathcal K'(s)\|\le C/s\), by spectral calculus. For a step forcing \(f=f_j\) on the \(j\)-th cell \([jh,(j+1)h)\), define \(I_h f\) by impulse jumps \(h f_j\) at \(jh\) and the same periodic constraint; thus \(I_h f(t)=\sum_j h\mathcal K((t-jh)\bmod T)f_j\) away from jump times. The zero first-cell control makes the \(j=0\) impulse absent, as in the source.

If \(t\) belongs to cell \(k\), write \(\ell=(k-j)\bmod n\). For \(\ell=0,1\), boundedness of \(\mathcal K\) bounds the norm of the difference of the impulsive and distributed cell coefficients by \(C h\). For \(\ell\ge2\) the lag has no jump in this cell and its minimum is at least \((\ell-1)h\). The derivative bound then gives \(Ch/(\ell-1)\) for this coefficient difference. Cauchy–Schwarz and \(\sum_j h\|f_j\|^2=\|f\|_2^2\) give
$$
\|(I_h-G)f\|_{L^\infty_tL^2_x}\le C\sqrt h\,\|f\|_2. \tag{4}
$$
This comparison uses the actual periodic impulse state and handles its discontinuity at every mesh point in the essential supremum.

**Control and costs.** Let \(E_h\) be cell averaging in time, set \(M_h\) to the left-endpoint multiplication mask with the first cell set to zero, and denote \(R_h=M_h E_h\). Since \(M_h\) commutes with \(E_h\), \(R_h\) is an orthogonal projection. The source impulse cost on \(f\in\operatorname{ran}R_h\) is exactly \(\frac12\|I_hf-y_d\|_2^2+\frac12\|f\|_2^2\), with impulses \(h f_j\). Let \(A_h=I_h R_h\) and \(A=GM\). The two minimizers on the entire Hilbert space are \((I+A_h^*A_h)^{-1}A_h^*y_d\) and \((I+A^*A)^{-1}A^*y_d\) and automatically lie in their corresponding ranges. By (4),
$$
\|A_h-A\|_{2\to2}\le C\sqrt h+\|(R_h-M)G^*\|_{2\to2}.
$$
Since \(R_h-M=M_h(E_h-I)+(M_h-M)\), the time-averaging part after \(G^*\) costs at most \(Ch\): Fourier in time and the eigenbasis of \(L\) give \(\|\partial_tG^*\|\le1\) on \(L^2\). The omitted first cell costs \(C\sqrt h\) from the \(L^2_tL^2_x\to L^\infty_tL^2_x\) bound for \(G^*\), which follows from the bounded adjoint kernel. On other cells, the mask discrepancy has spatial measure at most \(\delta(h)\). For \(w=G^*v\), Fourier in time and spectral calculus also give \(\|Lw\|_2\le\|v\|_2\). Dirichlet elliptic regularity and the usual \(H^2\) Sobolev embeddings bound \(\|w\|_{L^2_t L^q_x}\le C\|v\|_2\), with \(q=\infty\) for \(d\le3\), any finite \(q>2\) for \(d=4\), and \(q=2d/(d-4)\) for \(d\ge5\). Hölder's inequality gives the mask estimate with \(\sigma=1/2-1/q\). This proves \(\|A_h-A\|\le C(\sqrt h+\delta(h)^\sigma)\).

The first-order operators are bounded positive with inverses of norm at most 1. Their resolvent identity and uniform bounds on \(A_h,A\) therefore give the first control bound of (3). The state difference is \((I_h-G)u_n^*+G(u_n^*-u_*)\), so (4) and the bounded periodic kernel give the state bound in (3). The identity for each original minimum cost and the uniform bounds on \(u_n^*,u_*,y_n^*,y_*\) give the final estimate by subtracting squared norms. In particular the estimates concern the same objective, controls and physically impulsive state as the original problem.

## 3. Relation to prior work

The original exact time-dependent question and support convention are stated in §1.4. The same authors' published Theorem 1 has a fixed actuator. Gengsheng Wang, Donghui Yang and Yubiao Zhang's later sampled-data work concerns minimum time with a fixed actuator, while Huang and Yu discretize a time-optimal problem with an impulse heat constraint in space. The lower bound here uses only the restriction on the support in the original reconstruction, plus the exact optimality of the fixed continuous pair (1). [Trélat–Wang–Zhang, 15M1040670](https://doi.org/10.1137/15M1040670), [Wang–Yang–Zhang, time-optimal approximation](https://www.numdam.org/articles/10.1016/j.crma.2017.11.006/), [Huang–Yu, 10.3934/dcdsb.2025131](https://www.aimsciences.org/article/doi/10.3934/dcdsb.2025131).
