# Exact diagonal travel time for constant wind

[Research question card](../../../problems/open-systems/exact-diagonal-travel-time-for-constant-wind-f361c33b-e5a.md)

## Original problem

Fix v>0, eta>0, and the zero-tacking-cost control problem c=0 in the constant-wind regime sigma=0. Let (R_t,Theta_t) start from (r,pi/4), where r>eta, evolve under an admissible measurable {+1,-1}-valued tack control A, and let tau_eta^A=inf{t>=0:R_t<=eta} be the first hitting time of the target disk of radius eta centered at the origin. With V^eta(r,theta)=inf_A E_{r,theta}[tau_eta^A], where the infimum is over controls for which the controlled state equation has a strong solution and E_{r,theta}[tau_eta^A]<infinity, is V^eta(r,pi/4)=sqrt(2)(r-eta)/v? Equivalently, can no admissible (possibly non-piecewise-constant) zero-cost tacking control improve on the travel time sqrt(2)(r-eta)/v, although every piecewise constant strategy has exactly that travel time?

[Remark 5.3](https://arxiv.org/abs/2404.03773v4)

## Result

For every v>0, r>η>0 and σ=c=0, $V^\eta(r,\pi/4)=\sqrt2(r-\eta)/v$. The lower bound holds on each solution path under any measurable admissible control, with no bound on the number of switches or restriction on quadrant excursions. A deterministic one-switch control attains it.

## Proof and verification

[Ciccarella–Dalang–Vinckenbosch, arXiv:2404.03773v4](https://arxiv.org/html/2404.03773v4), equations (2.11)–(2.12), Definition 3.1, and Remark 6.3 just after Proposition 6.2. The earlier remark numbering on the card refers to the same issue. The original expects equality in the deterministic constant-wind limit at a diagonal starting point. The model with c=0 permits any measurable admissible tack process whose strong solution reaches the stopped radius in finite expectation.

**Scope.** For every v>0, r>η>0 and σ=c=0, \(V^\eta(r,\pi/4)=\sqrt2(r-\eta)/v\). The lower bound holds on each solution path under any measurable admissible control, with no bound on the number of switches or restriction on quadrant excursions. A deterministic one-switch control attains it.

Let x=R cosΘ and y=R sinΘ. Before the target, the deterministic version of (3.1) gives absolutely continuous R and Θ. By (2.11)–(2.12) and the polar-coordinate chain rule the Cartesian velocity has norm v in every one of the defined sectors, including the prescribed endpoint branches. For instance a radial sector has (\(\dot R,R\dot\Theta)=(-v,0)\), and in the remaining sectors the two terms are v times sine and cosine with signs. In the open first quadrant, the exact Cartesian velocities are (0,−v) on starboard (+1) and (−v,0) on port (−1), by substituting the first and second appropriate branches of (2.11) and (2.12).

Define \(H(x,y)=x_++y_+\). Almost everywhere along a solution,
\[
\dot H=1_{\{x>0\}}\dot x+1_{\{y>0\}}\dot y\ge -v.
\]
The positive-part chain rule here includes times on an axis: the derivative of an absolutely continuous coordinate vanishes at almost every time in any fixed level set. When both coordinates are positive, the indicated sum is exactly −v for either tack. With at most one positive coordinate the assertion follows from the norm bound, which concerns the full Cartesian velocity, or from \(\dot H=0\) if neither is positive. This proves \(H(x_t,y_t)\ge H(x_0,y_0)-vt\) up to the first hitting time, without tracking the switch times or using uniqueness of any other feedback.

The diagonal start has \(H(x_0,y_0)=\sqrt2r\). At the first hit, continuity gives \(R=\eta\) and \(H\le \sqrt2\,\eta\) by Cauchy–Schwarz, even if a coordinate is negative. It follows that every admissible trajectory takes at least \(\sqrt2(r-\eta)/v\). A port leg decreases x from \(r/\sqrt2\) to \(\eta/\sqrt2\), followed by a starboard leg taking y to \(\eta/\sqrt2\). The exact controlled path stays in the open first quadrant, the terminal state is its first point on the target circle, and its travel time is the claimed value. It is an admissible deterministic strong solution and does not require a discontinuous feedback on the diagonal.

The claim about *all* piecewise constant schedules in the Remark is stronger than the value identity and fails for the literal disk. If \(r/\sqrt2<\eta<r\), a permanent starboard leg hits at \(x=r/\sqrt2\), \(y=\sqrt{\eta^2-r^2/2}>0\). This hit is off the diagonal, so \(H\) there is strictly less than \(\sqrt2\eta\). Because \(\dot H=-v\) up to that hit, the constant-tack travel time is strictly larger. The optimum above uses the actual circular target and is unaffected.

[Author follow-up arXiv:2606.05964v2](https://arxiv.org/abs/2606.05964) concerns strong well-posedness down to radius zero for stochastic navigation. The revised August 2026 source itself retains the deterministic equality in Remark 6.3. Targeted exact title, author, diagonal equality, GitHub and Lean searches found the related sailing models and verification work, but no earlier treatment of the admissible-control lower bound in this exact model. The source's Fig. 1 illustrates equal travel distances along layline zigzags to a common target point; the positive-part estimate above pays the uniform control and disk boundary conditions.
