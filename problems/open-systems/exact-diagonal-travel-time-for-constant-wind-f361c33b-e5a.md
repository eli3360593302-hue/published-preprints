# Exact diagonal travel time for constant wind

[Read the full proof](../../proof-notes/2026-12-01/open-systems/exact-diagonal-travel-time-for-constant-wind-f361c33b-e5a.md)

**Independently checked answer**

## Original problem

Fix v>0, eta>0, and the zero-tacking-cost control problem c=0 in the constant-wind regime sigma=0. Let (R_t,Theta_t) start from (r,pi/4), where r>eta, evolve under an admissible measurable {+1,-1}-valued tack control A, and let tau_eta^A=inf{t>=0:R_t<=eta} be the first hitting time of the target disk of radius eta centered at the origin. With V^eta(r,theta)=inf_A E_{r,theta}[tau_eta^A], where the infimum is over controls for which the controlled state equation has a strong solution and E_{r,theta}[tau_eta^A]<infinity, is V^eta(r,pi/4)=sqrt(2)(r-eta)/v? Equivalently, can no admissible (possibly non-piecewise-constant) zero-cost tacking control improve on the travel time sqrt(2)(r-eta)/v, although every piecewise constant strategy has exactly that travel time?

[Remark 5.3](https://arxiv.org/abs/2404.03773v4)

## Result

For every v>0, r>η>0 and σ=c=0, $V^\eta(r,\pi/4)=\sqrt2(r-\eta)/v$. The lower bound holds on each solution path under any measurable admissible control, with no bound on the number of switches or restriction on quadrant excursions. A deterministic one-switch control attains it.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
