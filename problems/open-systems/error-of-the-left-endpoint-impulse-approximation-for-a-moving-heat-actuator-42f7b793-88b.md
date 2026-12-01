# Error of the left-endpoint impulse approximation for a moving heat actuator

[Read the full proof](../../proof-notes/2026-12-01/open-systems/error-of-the-left-endpoint-impulse-approximation-for-a-moving-heat-actuator-42f7b793-88b.md)

**Independently checked answer**

## Original problem

Can the original impulse approximation error estimates for periodic optimal heat tracking extend to time-dependent actuator domains with left endpoint frozen masks, in particular to a continuously moving domain as proposed by the authors?

Original heat PDE with homogeneous Dirichlet and periodic end condition, same quadratic tracking and L2 reference, original impulse times jT/n capturing omega(jT/n) and reconstruction by dividing impulse by T/n on the next cell. Continuity of the domain is the positive case singled out. It is sufficient to refute the proposed joint extension on one fixed continuously moving interval.

[Trélat–Wang–Zhang, SICON 54(5) 2787–2819, §1.4 headed Time-varying control domains and optimal design (journal p.2795, PDF p.9); arXiv:1509.05932v1 pp.6,8. Same Eq.(1.18) reconstruction and Eq.(1.19) control estimate.](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=9)

## Result

For the periodic heat tracking problem and the left-endpoint moving-mask impulse discretization in Trélat–Wang–Zhang §1.4, continuity of the actuator domain does not preserve their control error exponent. One fixed continuous family of intervals and one fixed tracking reference violate every algebraic $L^2$ control error rate. Arbitrary measurable motion can even defeat convergence. For general bounded smooth spatial domains, continuity of the actuator in measure still implies uniform-in-reference convergence of the controls and states. The estimate below gives its dependence on the modulus of motion and recovers the original algebraic orders under an explicit quantitative hypothesis.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
