# Interior Vecchia prediction without exterior conditioning

**Mathematics checked, prior coverage under review**

## Original problem

Let D be a bounded Lipschitz domain in R^d, d a positive integer, and let Y be a zero-mean Gaussian process with a fixed, known, positive-definite covariance K on R^d, restricted to D without conditioning Y to vanish outside D. Suppose the reciprocal spectral density of K is an even, uniformly elliptic polynomial ψ(ω)=Σ_{|j|≤s} a_j ω^{2j}, where s is an integer greater than d and ψ(ω)≥c(1+‖ω‖^{2s}) for every ω∈R^d and some c>0. For each n, observe Y at n distinct points x_1,…,x_n in D. Assume that, after adjoining an unobserved point x*∈D with dist(x*,∂D)>0, the ratio of the minimum distance between distinct locations or from a location to ∂D to the maximum distance from a point of D to the locations or ∂D stays between two positive constants as n→∞. Order the observed points by successively maximizing distance to previously ordered points, and let g*_n be the indices of the min(m(n),n) observed points nearest x*. Writing Y_n=(Y(x_1),…,Y(x_n)), does KL{Law(Y(x*)|Y_n) ‖ Law(Y(x*)|Y_{g*_n})}→0 as n→∞ when m(n)≤n and m(n)≥C(log n)^d for a sufficiently large constant C? This convergence is proved for the corresponding process conditioned to vanish outside D; does it persist without that boundary conditioning at interior x*?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 3.2, Vecchia approximation to GPs without boundary conditioning; quote: "For GP prediction without boundary conditioning, we conjecture that the true predictive distribution of unobserved variable at new input can be inferred accurately by u…](https://arxiv.org/abs/2401.15813)

## Result

Fixed known covariance with the reciprocal uniformly elliptic polynomial in (A3), regular fixed-domain designs in (A1)–(A2) including the distinct fixed interior target, and the unconditioned stationary Gaussian process restricted to that domain. Every $m(n)\to\infty$ gives convergence of the conditional KL in mean and probability. At the requested $m(n)\ge c(\log n)^d$ it gives convergence almost surely for the observations of the process, as well as the expected conditional KL. The observed input ordering has no further effect on the nearest-neighbour prediction at the appended target.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
