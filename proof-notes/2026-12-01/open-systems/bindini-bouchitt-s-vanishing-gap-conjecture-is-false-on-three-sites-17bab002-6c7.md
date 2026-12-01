# Bindini–Bouchitté's vanishing gap conjecture is false on three sites

[Research question card](../../../problems/open-systems/bindini-bouchitt-s-vanishing-gap-conjecture-is-false-on-three-sites-17bab002-6c7.md)

## Original problem

Fix an integer d≥1 and a lower semicontinuous function ℓ:[0,∞)→[0,∞] with ℓ(0)>0 and ℓ(r)→0 as r→∞. For every integer k≥2 and probability measure μ on R^d, let C_k(μ) be the infimum of ∫[2/(k(k−1)) Σ_{1≤p<q≤k} ℓ(|x_p−x_q|)] dP over probability measures P on (R^d)^k whose k marginals all equal μ. Fix any probability measure ρ on R^d and θ∈(0,1]. For each integer N≥2, minimize Σ_{k=2}^N [k(k−1)/(N(N−1))]a_k C_k(ρ_k) over a_k≥0 and probability measures ρ_k on R^d satisfying Σ_{k=1}^N a_k≤1 and Σ_{k=1}^N(k/N)a_kρ_k=θρ. Among the minimizers, choose one minimizing the difference between the largest and smallest indices k with a_k>0, and call those indices K_+(N) and K_−(N). Do K_−(N)/N and K_+(N)/N both converge to θ as N→∞?

[Section 2.2, The vanishing gap conjecture](https://arxiv.org/abs/2210.06532v1)

## Result

, Bindini–Bouchitté, [arXiv:2210.06532v1 §2.2, Conjecture 2.1, equation (2.4)](https://arxiv.org/html/2210.06532v1#S2.SS2), journal DOI [10.1515/ACV-2022-0085](https://doi.org/10.1515/ACV-2022-0085). In dimension one there is an admissible probability $\rho$ and $\theta=1/2$ for which **every** optimal stratification satisfies

$$
\limsup_{N\to\infty}K_-(N,\theta\rho)/N\le 35/72<1/2.
$$

This includes their optimum with least support gap and refutes even the weaker $\limsup$ assertion printed in (2.4). The very same certificate disproves the quadratic-scaling consequence of §3, $C_\infty(\rho/2)\le35/192<3/16=\tfrac14C_\infty(\rho)$. This is recorded once under #21783; #23499 is its overlapping same-witness implication. It does not address the independently restricted finite-$N$, positive-semidefinite-kernel equality in #21782.

## Proof and verification

**Scope and conclusion.** Bindini–Bouchitté, [arXiv:2210.06532v1 §2.2, Conjecture 2.1, equation (2.4)](https://arxiv.org/html/2210.06532v1#S2.SS2), journal DOI [10.1515/ACV-2022-0085](https://doi.org/10.1515/ACV-2022-0085). In dimension one there is an admissible probability \(\rho\) and \(\theta=1/2\) for which **every** optimal stratification satisfies
\[
 \limsup_{N\to\infty}K_-(N,\theta\rho)/N\le 35/72<1/2.
\]
This includes their optimum with least support gap and refutes even the weaker \(\limsup\) assertion printed in (2.4). The very same certificate disproves the quadratic-scaling consequence of §3, \(C_\infty(\rho/2)\le35/192<3/16=\tfrac14C_\infty(\rho)\). This is recorded once under #21783; #23499 is its overlapping same-witness implication. It does not address the independently restricted finite-\(N\), positive-semidefinite-kernel equality in #21782.

The primary searchable preprint retains the conjecture. The [authors' CVGMT entry](https://cvgmt.sns.it/paper/5761/) and author publication list identify it, and the journal issue confirms publication (the publisher rendering of direct DOI did not expose its full text in this search). The source cites Di Marino–Lewin–Nenna for gap estimates and states the two-point case. No checked author continuation or targeted paper/GitHub/Lean retrieval gave this three-site, same-cost counterexample.

## Finite-particle inequality on the original feasible class

Take \(\ell(r)=\mathbf1_{[0,1)}(r)\), which satisfies all of (H1)–(H3) and (H4). For a continuous variant with the same proof, take a nonincreasing continuous kernel equal to 1 on \([0,3/4]\), then linearly declining to 0 at \(3/2\), and zero thereafter. Set \(A=\delta_0\), \(B=(\delta_{-3/4}+\delta_{3/4})/2\), and \(\rho=(A+B)/2\). The three-site kernel has diagonal 1, center–endpoint entries 1, and endpoint–endpoint entries 0 off diagonal. If a configuration's empirical measure has masses \(a,b,c\) at these sites, let \(L=a+(1-a)/2\). Its quadratic cost including self-interaction satisfies
\[
 q=a^2+b^2+c^2+2a(b+c)
 \ \ge\ a^2+(1-a)^2/2+2a(1-a)
 \ =\ L+a(1-a)/2\ \ge\ L .
\]
For a \(k\)-particle plan the actual cost excluding self-interaction is \((kq-1)/(k-1)\). For every \(\sigma\) on the three sites and \(k\ge2\), averaging over any plan with all marginals \(\sigma\) therefore gives
\[
 \frac{k(k-1)}{N(N-1)}C_k(\sigma)
 \ \ge\frac{k^2 L(\sigma)-k}{N(N-1)},
 \qquad L(\sigma)=\tfrac12+\tfrac12\sigma(\{0\}).
\]
The same inequality holds with left side zero for \(k=1\), because \(L\le1\).

Now take any feasible stratification \((a_k,\rho_k)_{k=1}^N\) of \(\rho/2\) in [original (2.2)](https://arxiv.org/html/2210.06532v1#S2.E2). Every positive-weight \(\rho_k\) is supported on the three sites by nonnegativity of the barycenter decomposition. Write \(r_k=k/N\), \(r_-=\min\{r_k:a_k>0\}\). By extending \(L\) homogeneously and linearly to finite measures, \(\sum a_k r_k L(\rho_k)=\frac12L(\rho)=3/8\), while \(\sum a_k r_k=1/2\). Hence the cost of this stratification is at least
\[
 \frac{N}{N-1}\frac{3r_-}{8}-\frac1{2(N-1)}.               \tag{1}
\]
No assumptions on the component plans other than admissibility enter this bound.

## Unequal counts give a strict saving

For \(N\) divisible by 48, use only the classes \(k_A=5N/12\) and \(k_B=5N/8\). Use weights \(3/5,2/5\) with laws \(A,B\), respectively. The weights sum to 1 and the weighted counts are \(a_{k_A}r_{k_A}=a_{k_B}r_{k_B}=1/4\), so the original barycenter is exactly \(\rho/2\). The product plans have respective pair costs \(1\) and \(1/2\). The original objective of these competitors has limit
\[
 \frac35(5/12)^2+\frac25(5/8)^2/2
   =\frac5{48}+\frac5{64}=\frac{35}{192}.
\]
By the source's pointwise monotone limit for \(\overline C_N\), this bounds \(C_\infty(\rho/2)\) above. Combining (1) for any optimizer and this bound yields \(\limsup r_-\le(35/192)/(3/8)=35/72\). Existence in this example is also elementary: on the three sites use nonnegative mixture weights on the finitely many empirical configurations \(k=0,\dots,N\) with the stated barycenter, i.e. a finite compact feasible linear program. The support-gap tie-break thus causes no selection issue.

For unit mass the only feasible count in (2.2) is \(N\). The lower bound obtained from \(q\ge L\) gives \(\lim_N C_N(\rho)\ge L(\rho)=3/4\). Mixing the product laws \(A^{\otimes N}\) and \(B^{\otimes N}\) with weights \(1/2,1/2\) gives all coordinate marginals \(\rho\) and pair cost \(3/4\) exactly. Hence \(C_\infty(\rho)=3/4\), with the strict quadratic scaling gap at least \(1/192\).

The mass-saving mechanism is the coupling of occupancy with geometry: the configuration class with the higher same-location interaction uses fewer of the retained particles. Every comparison pays the same marginal, particle normalization and missing-mass budget as in the original.
