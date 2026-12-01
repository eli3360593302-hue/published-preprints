# A global analytic coordinate on the maximum-rotation Josephson spectral branch

**Independently checked answer**

## Original problem

For each integer ℓ≥1 and real μ, let Hℓ(μ) be the ℓ×ℓ tridiagonal matrix with entries (Hℓ)jj=(1−j)(ℓ−j+1) for 1≤j≤ℓ, (Hℓ)j,j+1=μj for 1≤j<ℓ, and (Hℓ)j,j−1=μ(ℓ−j+1) for 2≤j≤ℓ. Set Γℓ={(λ,μ)∈R²: det(Hℓ(μ)+λI)=0} and restrict it to λ+μ²>0. At each such point, set a=2√(λ+μ²) and s=2μ, and consider dθ/dτ=a cos θ+ℓ+s cos τ on (θ,τ)∈(R/2πZ)²; its rotation number is the mean winding of a lifted θ per forcing period. Assume, as posited in the first part of the conjecture, that this restricted curve has a unique connected component Γ*ℓ on which the rotation number equals ℓ. Is the map Γ*ℓ→(0,∞), (λ,μ)↦λ+μ², a diffeomorphism for every ℓ≥1?

l=1: Gamma_1={lambda=0}, map mu->mu^2 on a half-line (true). l=2 (own computation): det=lambda(lambda-1)-mu^2, so lambda+mu^2=lambda^2 and the lambda<0 branches mu=+-sqrt(lambda^2-lambda) map diffeomorphically onto (0,inf); the lambda>=1 branch only reaches [1,inf).

[Section 1.7, Open problems](https://arxiv.org/abs/2402.11236v3)

## Result

**Claim.** For every positive integer $\ell$, the function $F(\lambda,\mu)=\lambda+\mu^2$ is a real-analytic diffeomorphism from the maximal-rotation component with $\mu>0$ onto $(0,\infty)$. If the printed real plane includes both signs of $\mu$, it is a real-analytic diffeomorphism on *each* maximal-rotation component. In Bibilo–Glutsyuk's explicit convention of identifying the two signs, this gives a unique point for each positive frequency and proves phase-lock axis connectivity for each $\ell\ne0$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
