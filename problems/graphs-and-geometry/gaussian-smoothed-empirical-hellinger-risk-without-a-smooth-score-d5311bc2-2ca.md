# Gaussian-smoothed empirical Hellinger risk without a smooth score

**Independently checked answer**

## Original problem

For every integer d≥1, α>0, integer n≥1, and 0<h≤α², let X₁,…,Xₙ be i.i.d. from any probability distribution ρ on Rᵈ satisfying E exp(θᵀ(X−EX))≤exp(α²‖θ‖²/2) for every θ∈Rᵈ. Let φₕ be the density of N(0,hI_d), pₕ=ρ*φₕ, and p̂ₕ=n⁻¹∑ᵢ₌₁ⁿφₕ(·−Xᵢ); define H²(p,q)=∫(√p−√q)² dx. When ρ has an L-Lipschitz score ∇logρ and h≤1/(4L), it is known that E H²(p̂ₕ,pₕ)≤n⁻¹(Cα²log n/h)^{d/2}+4d/n for a universal constant C. Does this bound hold uniformly over all such α-subgaussian distributions ρ, without assuming that ρ has a smooth score?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 1.1, Main idea; quote: "In fact, we suspect whether (8) is true without the score smoothness."](https://arxiv.org/abs/2402.07747)

## Result

Gaussian-smoothed empirical Hellinger risk without a smooth score.

Let $d,n\ge1$ be integers, $\alpha>0$, $0<h\le\alpha^2$, and let $X_1,\ldots,X_n$ be i.i.d. with any $\alpha$-subgaussian law $\rho$ on $\mathbb R^d$. Write $\phi_h$ for the density of $N(0,hI_d)$, $p=\rho*\phi_h$, and $\widehat p=n^{-1}\sum_{i=1}^n\phi_h(\cdot-X_i)$. With the paper's unhalved squared Hellinger distance,

$$
\mathbb E H^2(\widehat p,p)
 \le \frac1n\left(\frac{(8/\pi)\alpha^2\log n}{h}\right)^{d/2}
       +\frac{4d}{n}.
$$

The source law may be atomic or singular. The proof only needs coordinate subgaussianity about the corresponding mean.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
