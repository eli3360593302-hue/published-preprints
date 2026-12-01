# An exact transverse maximum at the embedded four-dimensional Weyl tensor

**Partial progress**

## Original problem

For n∈{5,6}, let W=(W_{pqrs}) be a nonzero algebraic Weyl tensor on R^n (totally trace-free, with the Riemann symmetries and the first Bianchi identity). With summation over p,q,r,s,t,u=1..n, |W|^2=W_{pqrs}W_{pqrs} and Q(W)=2W_{pqrs}W_{ptru}W_{qtsu}+(1/2)W_{pqrs}W_{pqtu}W_{rstu}. Is the sharp constant C(n) in |Q(W)| ≤ C(n)|W|^3 equal to √6/4, the known sharp value for n=4?

Algebraic Weyl tensors (dimension 35 for n=5, 84 for n=6); sharp constant = max of |Q| on the unit sphere.

[Section 4.2, A numerical approach for the sharp constant in (2.7)](https://arxiv.org/abs/2403.08647)

## Result

The eigenvalue +18 is the radial direction by cubic homogeneity. The null eigenspace equals the infinitesimal rotation space, whose exact ranks 2,6,10 are verified by applying every elementary skew generator to U in its four slots and computing the resulting matrix rank. Invariance makes every rotation direction null. The remaining sphere directions therefore have strictly negative Hessian. The compact orbit is a smooth embedded manifold of critical points on the sphere. The Taylor expansion in normal coordinates along the orbit has a negative uniform quadratic term and a uniform cubic error, which yields the claimed strict local maximum modulo rotations. A finite random-start search (100 each in 5D and 6D, also cross-checked in 4D) found no exceeding ratio, but only the rational Hessian claims and consequence below use certification.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
