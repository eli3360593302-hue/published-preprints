# Uniform-grid wave tracking can lose a complete temporal quadrature

[Read the full proof](../../proof-notes/2026-12-01/open-systems/uniform-grid-wave-tracking-can-lose-a-complete-temporal-quadrature-f2ba52d4-7bb.md)

**Independently checked answer**

## Original problem

Does the original uniform-grid impulse approximation of the periodic quadratic heat tracking problem extend to the internally controlled Dirichlet wave equation under the geometric control condition emphasized by the authors?

Replace the first equation of (1.2) by y_tt=Delta y+chi_omega u, same quadratic displacement tracking, same prescribed grid times and periodic displacement, or both displacement and velocity for the natural energy model. Distributed interior actuator under continuous GCC, exact physical evolution.

[Trélat–Wang–Zhang 15M1040670 §1.4 More general evolution equations, pp.2794–2795; arXiv:1509.05932v1 PDF p.8, paragraph starting The case of hyperbolic equations.](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=8)

## Result

The wave analogue of the original uniform-grid impulse and sample-and-hold periodic optimal tracking estimates is false, even on an interval with a proper distributed control set satisfying the continuous geometric control condition. For every fixed irrational $T/(2\pi)>1$, a sequence of unit-norm tracking references and finer uniform meshes has state and optimal-value differences bounded below. At $T=2\pi\sqrt2$ the control error is also bounded below. The witness works both with periodic displacement alone and with the periodic displacement and velocity required for the usual wave energy state.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
