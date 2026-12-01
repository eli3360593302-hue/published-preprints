# A distance budget changes the fast-reset first-passage race

[Research question card](../../../problems/open-systems/a-distance-budget-changes-the-fast-reset-first-passage-race-14912430-532.md)

## Original problem

Replace the fixed reset count in the source truncated target search by a hard cumulative energy budget charged according to actual return displacement. Determine the two stopping transforms, and quantify the true large-rate budget and time scales in its Brownian half-line model.

Original Poisson attempts and instantaneous resets to fixed point, true absorbing target, nonnegative distance cost and pathwise killing on first attempted overshoot, preserving the exact saved budget and both terminal events. Half-line specialization uses fixed interior start/reset x_r=a>0 and cost A|x-a|^beta, A,beta>0.

[Phys. Rev. E 109 024103 (2024), §VI last paragraph, printed p. 11, changing additive energy per reset to displacement-dependent cost; §V A success-vs-exhaustion splitting and conditional times.](https://journals.aps.org/pre/pdf/10.1103/PhysRevE.109.024103)

## Result

The exact stopped-time transforms below hold for the original Markov search at any positive Poisson reset rate, arbitrary initial and reset positions with a positive reset-free chance of hitting before the clock, and any nonnegative finite measurable displacement cost. For Brownian search in the half-line with $x_0=x_r=a>0$, diffusivity $D>0$, and reset cost $A|x-a|^\beta$, $A,\beta>0$, we also give the joint fast-reset limit under every hard-budget scaling and the sharp fixed-budget success probability and conditional mean times.

## Proof and verification

Original question: Bressloff, [*Truncated stochastically switching processes*, Phys. Rev. E 109, 024103 (2024), §VI final paragraph, printed p. 11](https://journals.aps.org/pre/pdf/10.1103/PhysRevE.109.024103#page=11). The paper asks to replace the fixed maximum number of resets in its target-versus-exhaustion search by a displacement-dependent cost per reset. The allowed number of resets then depends on the actual trajectory. We retain the source's kill-on-first-excess rule and both terminal events.

**Scope.** The exact stopped-time transforms below hold for the original Markov search at any positive Poisson reset rate, arbitrary initial and reset positions with a positive reset-free chance of hitting before the clock, and any nonnegative finite measurable displacement cost. For Brownian search in the half-line with \(x_0=x_r=a>0\), diffusivity \(D>0\), and reset cost \(A|x-a|^\beta\), \(A,\beta>0\), we also give the joint fast-reset limit under every hard-budget scaling and the sharp fixed-budget success probability and conditional mean times.

## 1. Target capture and budget exhaustion

Let \(\tau\) be the first target hit in a free search from \(x\), and \(E\) the independent exponential reset clock of rate \(r>0\). Write \(B\ge0\) for the budget remaining. On \(E<\tau\) the attempted reset from \(X_E\) costs \(c(|X_E-x_r|)\). If the cost is at most \(B\), the reset is made, that amount is deducted, and the search restarts from \(x_r\). At a proposed cost strictly greater than \(B\) the process is killed at time \(E\). This event records the unaffordable proposal and does not spend any subsequent search time. Let \(J\) be the terminal outcome, capture or exhaustion, and let \(T\) be the actual time to either outcome.

For \(s\ge0\), define
$$
\phi_s(x)=\mathbb E_x[e^{-s\tau};\,\tau<E],\qquad
K_{s,x}(du)=\mathbb E_x[e^{-sE};\,E<\tau,\ c(|X_E-x_r|)\in du].
\tag{1}
$$
The latter is the pushforward by the cost of \(r\) times the killed free spatial resolvent at \(r+s\). It keeps the duration and the displacement of the same free excursion. Then the two stopped-time transforms \(F_j(s,x,B)=\mathbb E_x[e^{-sT};J=j]\), with subscripts \(a\) for capture and \(b\) for exhaustion as in the source, obey
$$
\begin{aligned}
F_a(s,x,B)&=\phi_s(x)+\int_{[0,B]}F_a(s,x_r,B-u)K_{s,x}(du),\\
F_b(s,x,B)&=K_{s,x}((B,\infty))+\int_{[0,B]}F_b(s,x_r,B-u)K_{s,x}(du).
\end{aligned}
\tag{2}
$$
These equations follow by conditioning on the first attempt, including on its actual cost. At the reset point the convolution operator over affordable amounts has norm at most \(K_{s,x_r}([0,\infty))\le1-\phi_0(x_r)<1\). Thus (2) has a unique bounded solution, computed by a convergent Neumann expansion on the budget coordinate and one initial step from \(x\). It gives the splitting probabilities at \(s=0\) and conditional mean times as \(-\partial_s F_j(0,x,B)/F_j(0,x,B)\) where the probability is positive. These derivatives are finite: the true time is bounded by the time of the unrestricted resetting search coupled to continue after an unaffordable attempt, and the latter has at most geometric trials with finite mean elapsed per trial. For a constant cost \(c_*>0\), the allowed number is \(\lfloor B/c_*\rfloor\), and (2) becomes the original fixed-count formulas of §V A, with equality allowed at the budget.

The unrestricted time–cost transform of [Sunil–Blythe–Evans–Majumdar, arXiv:2304.09348, Eq. (10)](https://arxiv.org/html/2304.09348) already determines \(F_a\): since every cost is nonnegative, capture before exhaustion is equivalent to the *unrestricted* cumulative cost at target detection being at most \(B\). Another exact deduction is available for \(F_b\). Let \(H_s(x)\) be the unrestricted first-passage transform. If the unrestricted search is continued through the unaffordable attempted reset, its future starts freely at \(x_r\). Hence
$$
H_s(x)=F_a(s,x,B)+F_b(s,x,B)H_s(x_r).
\tag{3}
$$
Equations (2) give direct computation and the precise stopping geometry. A pathwise budget changes both the stopping time and the probability of finding the target.

## 2. The critical hard budget and joint fast-reset limit

In the half-line write
$$
\zeta=\sqrt{r/D},\qquad p=e^{-a\zeta},\qquad
\mu_r=\mathbb E[A|X_E-a|^\beta\mid E<\tau].
\tag{4}
$$
The number \(G\) of resets before unrestricted target hit is geometric on \(0,1,\ldots\), with \(\Pr(G\ge n)=(1-p)^n\). Generate \(G\) independently of an infinite sequence of i.i.d. unsuccessful cycles \((C_i,E_i)\) and of the terminal successful duration \(V\). In each of the unsuccessful cycles \(C_i\) and \(E_i\) retain their joint conditional law on \(E<\tau\). Independence across these arrays is an exact representation because the trial outcomes and their conditional histories form a product after each reset.

Without target conditioning the random variable \(\zeta(X_E-a)\) has density \(e^{-|z|}/2\), by sampling a free Brownian path at \(E\). Also \(rE\) is standard exponential. Removing the target-first event of probability \(p\to0\) preserves these limits and convergence of every fixed moment by uniform integrability from the unconditional distributions. In particular
$$
\mu_r\sim A\Gamma(\beta+1)\zeta^{-\beta},\qquad
\mathbb E[rE_i]\to1,\qquad
\sup_{r\ \mathrm{large}}\bigl(\mathbb E[(C_i/\mu_r)^2]+\mathbb E[(rE_i)^2]\bigr)<\infty .
\tag{5}
$$
The terminal successful duration \(V\), with law \(\tau\mid\tau<E\), has transform
$$
\mathbb E[e^{-u rV}]=e^{-a\zeta(\sqrt{1+u}-1)},\qquad
\mathbb E[rV]=\frac{a\zeta}{2},\qquad
\operatorname{Var}(rV)=\frac{a\zeta}{4}.
\tag{6}
$$
This is the free Brownian first-passage transform evaluated at \(r(1+u)\) divided by its value at \(r\).

Let \(S_0=0\), \(S_n=\sum_{i=1}^n C_i\), and \(N_B=\inf\{n\ge1:S_n>B\}\) in the hypothetical array of unsuccessful attempts. The true stopped process is represented exactly by
$$
1_{\rm capture}=1_{\{G<N_B\}},\qquad
T=\sum_{i=1}^{\min(G,N_B)}E_i+1_{\{G<N_B\}}V.
\tag{7}
$$
In particular, on exhaustion the final, unaffordable attempt contributes its true waiting duration. The capture event depends on the very same costs that are paired with the cycle durations.

Suppose \(B=B_r\) and \(pB_r/\mu_r\to b_\infty\in[0,\infty]\). For each fixed \(M<\infty\), Doob's \(L^2\) inequality and (5) give uniform convergence in probability over integers \(n\le M/p\), for both arrays,
$$
\max_{n\le M/p}\left|pS_n/\mu_r-pn\right|\ \longrightarrow\ 0,\qquad
\max_{n\le M/p}\left|rp\sum_{i=1}^n E_i-pn\right|\ \longrightarrow\ 0.
\tag{8}
$$
For example, the squared maximal centered error is bounded by \(4p^2\lfloor M/p\rfloor\) times a uniform single-cycle variance. The drift correction in the time array is at most \(M|\mathbb E[rE_i]-1|\). No independence between the two coordinates is required. Monotonicity and (8) imply \(pN_{B_r}\to b_\infty\) in probability, using comparisons at any finite \(M\) when \(b_\infty=\infty\). The geometric clock gives \(pG\Rightarrow Z\) for \(Z\) standard exponential, while \(rpV\to0\) in \(L^2\) by (6). Returning through (7) and the absence of an atom at a finite \(b_\infty\) yields
$$
(1_{\rm capture},\,rpT)\ \Longrightarrow\
(1_{\{Z<b_\infty\}},\,\min(Z,b_\infty)).
\tag{9}
$$
At zero budget parameter the limiting pair is \((0,0)\), and at an infinite budget parameter it is \((1,Z)\). At \(0<b_\infty<\infty\) the limiting capture probability is \(1-e^{-b_\infty}\). The rescaled conditional mean time tends to \(1-b_\infty/(e^{b_\infty}-1)\) for capture and \(b_\infty\) for exhaustion. Indeed \(rpT\) is bounded by the scaled unrestricted time in the same representation, whose second moments are uniformly bounded by the independent geometric \(G\), the two moment estimates for \(rE_i\) and the bound on \(rpV\). This pays the moment return in (9).

The critical scale of the hard energy budget is \(A\Gamma(\beta+1)\zeta^{-\beta}e^{a\zeta}\). Resetting more often decreases the cost of an individual reset only polynomially, but successful excursions become exponentially rare. Their competition, rather than the mean cost of one reset, determines whether a budget is adequate.

## 3. Sharp fixed-budget probabilities and conditional means

Now let \(B>0\) be fixed and put \(h=B/\mu_r\to\infty\), with \(ph\to0\). As in (8), the cost sums at indices of order \(h\) give \(N_B/h\to1\) in probability. For a uniform moment bound, there are \(c_0,\delta>0\) with \(\Pr(C_i/\mu_r\ge c_0)\ge\delta\) for every sufficiently large \(r\), by convergence to the positive scaled free displacement law. Thus \(N_B\) is stochastically bounded by the number of trials to collect \(\lfloor h/c_0\rfloor+1\) successes of probability \(\delta\). This implies \(E[N_B^j]=O(h^j)\) for each fixed positive integer \(j\), and \(E N_B\sim h\). Conditioning on the resource clock in (7) gives
$$
\Pr({\rm capture})=E[1-(1-p)^{N_B}]
\ \sim\ ph
\ \sim\ \frac{B\,\zeta^\beta e^{-a\zeta}}{A\Gamma(\beta+1)}.
\tag{10}
$$
The initial approximation error is at most \(p^2E[N_B^2]/2\).

Under exhaustion, the elapsed time comes from the hypothetical attempts through index \(N_B\). The centered duration sum stopped at \(N_B\) satisfies
$$
\mathbb E\!\left[\max_{j\le N_B}\left|\sum_{i=1}^j(rE_i-\mathbb E[rE_i])\right|^2\right]
\le4\,\operatorname{Var}(rE_1)\,\mathbb E N_B=O(h).
\tag{11}
$$
This applies even though \(C_i\) and \(E_i\) are dependent, because \(\{i\le N_B\}\) is measurable before the \(i\)-th pair. The stopped martingale square identity followed by Doob proves (11). Since exhaustion has probability tending to one, (11) and the moment bounds yield \(E[T\mid{\rm exhaust}]\sim h/r\).

For capture, conditional on the array of unsuccessful pairs each allowed number \(j=0,\ldots,N_B-1\) before capture has weight \(p(1-p)^j\). Hence
$$
E[G;\,G<N_B]=p\,E\sum_{j=0}^{N_B-1}j(1-p)^j\sim \frac{ph^2}{2}.
\tag{12}
$$
Here \(N_B/h\to1\) with bounded third moments gives \(E[N_B(N_B-1)]\sim h^2\). The effect of replacing \((1-p)^j\) by one is bounded by \(O(p^2 E[N_B^3])=o(ph^2)\). To transfer (12) to the actual time of those attempts, let \(M_B\) denote the absolute maximum in (11). Its capture-conditioned expectation is bounded by \(pE[N_B M_B]/\Pr({\rm capture})=O(\sqrt h)=o(h)\), using conditional independence of \(G\), Cauchy–Schwarz and (10)–(11). The terminal successful duration is independent of the capture event and has the exact mean (6). Combining the two contributions gives
$$
E[T\mid{\rm capture}]
=\frac{a}{2\sqrt{Dr}}+(1+o(1))\frac{B}{2r\mu_r},
\qquad
E[T\mid{\rm exhaust}]
=(1+o(1))\frac{B}{r\mu_r}.
\tag{13}
$$
For fixed \(B\), the terminal Brownian excursion dominates the conditional capture time when \(0<\beta<1\), competes at \(\beta=1\), and is lower order for \(\beta>1\). The exhaustion time itself scales as \(r^{\beta/2-1}\). Thus a fixed maximum reset count cannot substitute for the actual displacement budget, even at the level of conditional time scaling.

## Prior scope and reuse

The original fixed-count truncation is recovered exactly in (2). The unrestricted work transform of Sunil et al. is explicitly inherited through (3); it already gives the success probability at any fixed \(r\) by cost truncation. The distinct result here is the simultaneous stopped-time and budget scale (9), and the small split mass in (10) with its time decomposition (13). The two-terminal renewal reuses the same first-event bookkeeping as #27480 and #27502, but budget exhaustion is indexed by accumulated actual displacements. The triangular two-coordinate estimate (8) and the rare-event reweighting (12) are the additional steps needed for the limiting statements.
