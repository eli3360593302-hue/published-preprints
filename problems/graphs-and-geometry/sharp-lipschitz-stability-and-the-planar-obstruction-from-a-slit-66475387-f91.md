# Sharp Lipschitz stability, and the planar obstruction from a slit

**Independently checked answer**

## Original problem

Let N≥2, let B⊂R^N be the centered ball of volume 1, let P denote De Giorgi perimeter, and let λ1(Ω) be the first Dirichlet eigenvalue of an open set Ω. Write ω_N for the volume of the radius-one ball, j_{N/2−1} for the first positive zero of the Bessel function of order N/2−1, and c*_N=N²(N+1)/[4j_{N/2−1}²(j_{N/2−1}²−N)ω_N^{1/N}]. For every 0<c<c*_N, B is a local minimizer of P−cλ1 among unit-volume convex bodies; for c>c*_N, smooth convex counterexamples approach B. Nonoptimal stability is also known for simply connected planar sets and for small Lipschitz perturbations in every N≥2. Does the same optimal threshold hold in these larger classes: for every 0<c<c*_2, does there exist δ>0 such that P(Ω)−cλ1(Ω)≥P(B)−cλ1(B) for every simply connected open Ω⊂R² of volume 1 and finite perimeter with |Ω△B|≤δ; and, for every N≥3 and every 0<c<c*_N, does there exist η>0 such that the same inequality holds for every B_h={tx(1+h(x)):x∈∂B, 0≤t<1} with h∈W^{1,∞}(∂B), ||h||_{W^{1,∞}(∂B)}≤η, |B_h|=1, and barycenter at the origin?

Known: sharp threshold among convex bodies; non-optimal constants (Payne-Weinberger type) for simply connected planar sets and small Lipschitz perturbations.

[Section 1.2.2, Strong stability for P - lambda_1](https://arxiv.org/abs/2304.12157)

## Result

For the actual Lipschitz $h$, the volume and first-moment formulas give $\left|\int h\right|+\left|\int \theta h\right|\le C\|h\|_{L^2}^2$, where $\theta=x/r$ on the boundary. The first moment is $\frac{r^2}{N+1}\int\theta(1+h)^{N+1}\,dS$, so both bounds are direct Taylor estimates. Consequently $\|h-h_T\|_{H^1}\le Cs^2\le C\epsilon s$ for its projection $h_T$ onto $E_T$. Continuity of the quadratic form gives $Q_c(h)\ge\kappa s^2-O(\epsilon s^2)$. Equation (2) proves strict local minimality for every $c<c_N^*$ in the prescribed class. The smooth convex counterexamples for $c>c_N^*$ from the source belong to this Lipschitz class after centering.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
