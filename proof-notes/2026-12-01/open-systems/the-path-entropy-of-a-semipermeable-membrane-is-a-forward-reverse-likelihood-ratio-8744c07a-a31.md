# The path entropy of a semipermeable membrane is a forward–reverse likelihood ratio

[Research question card](../../../problems/open-systems/the-path-entropy-of-a-semipermeable-membrane-is-a-forward-reverse-likelihood-ratio-8744c07a-a31.md)

## Original problem

Relate the actual finite-time stochastic entropy of diffusion through a semipermeable membrane to a forward-versus-reversed path-law likelihood and identify the interface contribution. Determine what changes for directional bias and true one-way paths.

Original overdamped diffusion on the split physical domain with fixed membrane, local-time-triggered permeability, homogeneous diffusion and usual reflected sides. Forward and reflected-in-time driving protocol; reverse experiment initialized at forward final law. Unbiased or both rates positive, with one-way singular limit addressed separately. Regular positive initial and evolving densities for finite entropy; separately handle source ring with regular versus point resetting.

[Phys. Rev. Research 6, 023283 (2024), §V first open direction and Eqs. (5.1)–(5.2), with §II Eqs. (2.17), (2.21), (2.32) and §III/App. A local-time interface process.](https://journals.aps.org/prresearch/pdf/10.1103/PhysRevResearch.6.023283)

## Result

The path entropy of a semipermeable membrane is a forward–reverse likelihood ratio.

The finite-time identity holds for the paper's original nonsticky membrane diffusion on a split line or on the two sides of a smooth compact separating hypersurface, including exterior reflecting walls if present. The two directional permeabilities are fixed and positive or the membrane is reflecting. The drift can depend on time and is smooth with the same trace from both sides as in the source; local smoothness and nonexplosion suffice for the path identity. Densities are strictly positive with regular traces for the trajectory decomposition; the averaged formulas require the corresponding finite integrals and vanishing outer boundary terms at infinity. The same identity extends to the source's symmetric ring with a strictly positive regular resetting density. A genuinely one-way membrane or a point-reset clock gives singular path events for the same physical-protocol reversal.

## Proof and verification

Original question: Bressloff, [*Entropy production for diffusion processes across a semipermeable interface*, Phys. Rev. Research 6, 023283 (2024), §V, Eqs. (5.1)–(5.2)](https://journals.aps.org/prresearch/pdf/10.1103/PhysRevResearch.6.023283#page=13). The paper asks whether its stochastic entropy through a semipermeable interface equals the log ratio of forward and backward path probabilities. The model and physical entropy are those of Eqs. (2.1), (2.17), (2.21), (2.32) and §III.

**Scope.** The finite-time identity holds for the paper's original nonsticky membrane diffusion on a split line or on the two sides of a smooth compact separating hypersurface, including exterior reflecting walls if present. The two directional permeabilities are fixed and positive or the membrane is reflecting. The drift can depend on time and is smooth with the same trace from both sides as in the source; local smoothness and nonexplosion suffice for the path identity. Densities are strictly positive with regular traces for the trajectory decomposition; the averaged formulas require the corresponding finite integrals and vanishing outer boundary terms at infinity. The same identity extends to the source's symmetric ring with a strictly positive regular resetting density. A genuinely one-way membrane or a point-reset clock gives singular path events for the same physical-protocol reversal.

## 1. Path space and normalization

Work on the split domain. A boundary point \(z\) has two states \(z^-,z^+\). The physical coordinate \(Y\) is continuous at a membrane transfer, but the side-marked process \(X\) jumps. Let \(k_-,k_+\) denote the physical permeability factors in the common outward current,
$$
j(z,t)=k_-p_-(z,t)-k_+p_+(z,t).
\tag{1}
$$
Thus in Eq. (2.1c), \(k_-=\kappa_0/2\) and \(k_+=\sigma\kappa_0/2\). At the membrane the source's Skorokhod regulator on side \(i\) is \(K_i=D\) times the one-sided occupation density, as in Eqs. (3.1), (A2), (A8). The compensator for a *true* transfer out of side \(i\) is
$$
\frac{k_i}{D}\,dK_i .
\tag{2}
$$
For example, at a symmetric membrane the Appendix (A6) trial rate per regulator is \(\kappa_0/D\), and the unbiased redraw changes the side with probability \(1/2\). Discarding redraws that stay on the same side gives (2), since the exponential local-time clock is memoryless. For two directional rates set (2) directly, equivalently via a local-time clock and biased redraw. Take \(b(t,y)=F(t,y)/\gamma\) and diffusivity \(D>0\). With \(n\) the local inward normal on each reflected side (including any outer wall), the continuous physical path on all segments has drift \(b\,dt\), Brownian increment \(\sqrt{2D}\,dW\), and reflection \(n\,dK\).

For a finite horizon \(T\), let \(\mathsf P\) be the forward law starting from density \(p_0\), and let \(\mathsf P^{\gets}\) run the *same physical membrane* and drift schedule \(b(T-t,y)\), starting from the forward final density \(p_T\). Write \(\Theta\mathsf P^{\gets}\) for its pullback by path reversal, reversing left and right limits at every transfer so the reversed process is again right continuous. The likelihood compares these two experiments. Reversing the movie drawn from the forward law alone would change the meaning of the entropy when the driving protocol is time dependent.

## 2. The likelihood on the actual snapping-out paths

For two positive permeabilities put \(m_-=k_+/k_-\) and \(m_+=1\); for a reflecting membrane use \(m_i=1\). The zero-drift snapping-out process is reversible with respect to reference measure \(m_i\,dy\) on side \(i\). To see this, the boundary jump compensator in (2) cancels the test function's local-time term when
$$
D\partial_{n_i}f_i=k_i(f_i-f_j).
$$
The reflected outer boundary has zero normal derivative. Integrating \(-D\Delta\) by parts with these boundary conditions produces the symmetric form
$$
D\sum_i m_i\int_{\Omega_i}\nabla f_i\cdot\nabla g_i\,dy
+c\int_{\mathcal S}(f_--f_+)(g_--g_+)\,dS,\qquad
c=m_-k_-=m_+k_+ .
\tag{3}
$$
The corresponding heat generator is the zero-drift reflected diffusion with transfers (2), by the reflected Itô martingale and the same Robin coupling. Its symmetric semigroup and conservation give a reversal-invariant reference path measure \(\mathsf R\) over any finite horizon, with initial measure \(m_i\,dy\). This measure may be sigma-finite on an unbounded domain; symmetry of the transition kernels still equates the reversed cylinder measures with the forward ones. The heat generator and its finite-horizon path law can also be constructed by sewing reflected excursions with the exponential regulators. To see finite-time nonexplosion of membrane transfers, use a bounded smooth test whose inward derivative is one near the membrane, whose two traces there are equal, and which vanishes near any outer wall. Itô's formula up to the \(n\)-th transfer bounds the expected stopped regulator uniformly in \(n\) for bounded drift. The count compensator (2) then bounds the expected stopped count uniformly in \(n\), so the probability of reaching \(n\) transfers before the horizon tends to zero. The same argument after spatial localization treats locally bounded drives with nonexplosive paths.

For a bounded smooth drift, Girsanov relative to \(\mathsf R\) gives the conditional log density, after conversion to the Stratonovich integral,
$$
\log L_b
=\frac1{2D}\int_0^T b(t,Y_t)\circ dY_t
-\frac12\int_0^T\nabla\cdot b(t,Y_t)\,dt
-\frac1{2D}\int_0^T b(t,Y_t)\cdot n\,dK_t
-\frac1{4D}\int_0^T |b(t,Y_t)|^2\,dt .
\tag{4}
$$
Indeed the continuous reference martingale is \((dY-n\,dK)/\sqrt{2D}\). The stochastic exponential changes only its drift. The finite transfer-count martingales have zero covariation with this continuous stochastic logarithm, so their compensators remain (2); equivalently use the same exponential local-time sewing with each reflected segment changed by Girsanov. The initial law contributes \(p_0(X_0)/m(X_0)\). For the backward experiment use \(p_T\) and the reversed drive. The occupation definition of the regulator ensures that \(dK\) and the side of its normal are invariant under reversing the movie, except for the reversal of time itself. A transfer time carries no regulator atom. The Stratonovich integral changes sign under reversal, as seen by reversing its symmetric Riemann sums, while all three other terms in (4) agree. These comparisons may be made under the reversible reference and then on its equivalent finite-time probability laws. For locally smooth drives, apply the bounded argument on the event that the entire path stays in a fixed compact region using a drive cutoff equal to the original there. These events are reversal invariant and exhaust nonexplosive finite paths, so the result extends by localization.

Consequently, for positive data, the finite-time log likelihood is exactly
$$
\begin{aligned}
\Sigma_T(X)
:=\log\frac{d\mathsf P}{d(\Theta\mathsf P^{\gets})}(X)
&=\log\frac{p_0(X_0)}{p_T(X_T)}
+\frac1D\int_0^T b(t,Y_t)\circ dY_t
+\sum_{\mathrm{transfers}\;i\to j}\log\frac{k_i}{k_j}.
\end{aligned}
\tag{5}
$$
The jump logarithm is \(0\) for a symmetric membrane. For positive directional rates, its sum is \(\log[m(X_T)/m(X_0)]\), since a transfer contributes \(m_j/m_i=k_i/k_j\). In the reflecting case the sum is empty. Formula (5) both proves the likelihood identity and specifies the heat and chemical entropy in that identity. The Einstein relation gives \(b/D=F/T_{\rm bath}\). Under equivalence the integral fluctuation identity \(\mathbb E_{\mathsf P} e^{-\Sigma_T}=1\) follows by integrating the inverse likelihood. If the initial data have zeros, use the same likelihood on its actual forward support. For an atomic initial law the unconditioned forward path measure can have an endpoint singularity, so one may start the entropy comparison at a positive time with regular densities.

## 3. Recovering the membrane entropy and the source's mean

Between transfers apply the Stratonovich chain rule to \(-\log p(t,X_t)\). Across a transfer \(i\to j\) at \(z,t\) this system entropy increases by \(\log[p_i(z,t)/p_j(z,t)]\). Thus the actual discrete interfacial contribution to (5), after combining system and chemical entropy, is
$$
\Sigma_{\mathcal S,T}
=\sum_{(t,z,i\to j)}
\log\frac{k_i p_i(z,t)}{k_j p_j(z,t)} .
\tag{6}
$$
The continuous part is the time-dependent chain rule with the bulk force integral. At a symmetric membrane, (6) is precisely the trajectory sum whose compensator is represented formally by the boundary term in (3.10) of the source. In particular the jump at a net transfer is evaluated on its actual two traces, and a redraw that stays put contributes zero.

For a smooth test \(g\) on the membrane and bounded time interval, the one-sided mean occupation identity is
$$
\mathbb E\!\int_0^T g(t,Y_t)\,dK_i(t)=
D\int_0^T\!\!\int_{\mathcal S}g(t,z)p_i(t,z)\,dS\,dt.
\tag{7}
$$
For a direct justification, multiply \(g\) extended along the inward normals by \(u_\varepsilon(d)\), where \(d\) is the inward distance and \(u_\varepsilon(0)=0\), \(u_\varepsilon'(d)=(1-d/\varepsilon)_+\). Use this test on side \(i\) and zero on the other. The two membrane traces match at zero. In Itô's formula the normal derivative gives \(\int g\,dK_i\), and the second derivative gives \(-D\varepsilon^{-1}\int g\,1_{0<d<\varepsilon}\,dt\). The bounded \(O(\varepsilon)\) test values vanish. First-derivative terms supported in the shrinking layer, all remaining \(O(\varepsilon)\) terms, and the martingale vanish in \(L^1\) under bounded local densities (for the martingale use its \(L^2\) quadratic-variation bound). Integrating the layer in normal coordinates gives (7), using the interior trace of \(p_i\) and the collar Jacobian tending to one. The identity also holds at reflecting outer walls with their own inward regulator.

Combining (2), (6), and (7), the mean membrane production rate is
$$
\int_\mathcal S
\bigl(k_-p_--k_+p_+\bigr)
\log\frac{k_-p_-}{k_+p_+}\,dS .
\tag{8}
$$
It is nonnegative and uses the physical membrane flux. For \(k_-=k_+\), (8) is exactly Eqs. (2.17), (2.37). For asymmetric transmission it is Eq. (2.21), with the added chemical term \(j\log(k_-/k_+)\) relative to the density-only expression in Eq. (2.17). Keeping the asymmetric chemical contribution is necessary for (5); the bare density logarithm alone misses the probability ratio of opposite transfers.

For completeness, the expectation of the heat in (5) is \(\int_0^T\!\int b\cdot J/D\,dy\,dt\), where \(J=bp-D\nabla p\). Converting the Stratonovich integral leaves \(b\cdot bp/D+p\nabla\cdot b\) in the interior plus \(p\,b\cdot n\) on the reflecting boundary by (7). Integration by parts cancels these boundary terms against those in \(p\nabla\cdot b\). Differentiating the mean system entropy using \(\partial_t p=-\nabla\cdot J\) and adding this heat then yields \(\int |J|^2/(Dp)\) in the bulk, plus (8) after the chemical term. This verifies the ensemble return, not just the formal jump logarithm. In a stationary driven model the integral divided by \(T\) is the steady rate appearing in Eq. (5.2).

## 4. Resetting on the source's ring and singular one-way limits

On the source's symmetric cut ring, let reset locations have a normalized density \(s(y)>0\) and density bounded away from zero for uniform finite logarithms. Use the zero-drift membrane process with *uniform* resets at the same rate as a reversible reference; its reset transitions are symmetric under uniform volume measure. The physical reset likelihood multiplies by \(Ls(y)\) at each reset arrival \(y\) on a ring of length \(L\). The waiting clock has the same intensity, so it contributes no compensator difference. Under reversal a physical reset \(x\to y\) becomes \(y\to x\), giving \(\log[s(y)/s(x)]\) in (5), in addition to the endpoint law and the (symmetric) membrane term. Grouping this with the system entropy increment at the reset gives the jump log ratio \(\log[p(x,t)s(y)/(p(y,t)s(x))]\). Its expectation per unit time is
$$
r\iint p(x,t)s(y)\log\frac{p(x,t)s(y)}{p(y,t)s(x)}\,dx\,dy
=r\{D_{\rm KL}(p_t\Vert s)+D_{\rm KL}(s\Vert p_t)\},
\tag{9}
$$
agreeing with the source's Eq. (4.10). The membrane crossings and their compensators are preserved, and (8) still holds. A point reset, by contrast, has positive forward probability of a jump into that point from a different position; the reversed experiment with the same point reset has zero probability for the corresponding outgoing reset jump. Thus absolute continuity fails on the reset event and a finite same-protocol log likelihood does not represent the source's point-reset entropy functional.

Likewise if \(k_->0\) and \(k_+=0\), any witnessed \(-\to+\) transfer has zero probability under \(\Theta\mathsf P^{\gets}\). Whenever such transfers have positive forward probability, this is a singular component, not a finite asymmetric correction. The analogous statement holds when the directions are exchanged. These support statements distinguish a vanishing probability of one direction from a reflecting membrane, where both directions are absent and (5) has no jump term.

## Prior scope

[Lejay, Ann. Appl. Probab. 26 (2016)](https://doi.org/10.1214/15-AAP1131), [Li–Sun, AIHP 56 (2020)](https://doi.org/10.1214/19-AIHP1028), and [Bressloff, PRE 107 (2023)](https://doi.org/10.1103/PhysRevE.107.014110) supply the snapping-out process, its Dirichlet structure and higher-dimensional renewal framework. [Kay–Giuggioli, PRR 7 (2025)](https://doi.org/10.1103/PhysRevResearch.7.013097) give membrane crossing counts and asymmetric local-time Poisson rules. The earlier entropy paper computes the ensemble contribution and presents a formal stochastic construction. The extra step resolving its Eq. (5.1) is the finite-time same-path comparison (4)–(5), including cancellation of the orientation-reversed regulators, the actual crossing log ratio, and the source ensemble return. A crossing-count distribution or an entropy integration by parts by itself does not determine that path measure comparison.
