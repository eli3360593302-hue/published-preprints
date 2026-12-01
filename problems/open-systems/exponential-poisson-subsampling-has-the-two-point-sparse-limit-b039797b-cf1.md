# Exponential Poisson subsampling has the two-point sparse limit

**Mathematics checked, prior coverage under review**

## Original problem

Fix λ>0, β₀∈R, and β₁<0. Consider Poisson regression with X having density f_X(x)=λ exp(−λx) on [0,∞) and Y conditional on X=x having Poisson distribution with mean exp(β₀+β₁x). For each α∈(0,1), let ξ*α be the locally D-optimal subsampling measure: it maximizes log det M(ξ;β₀,β₁) over measures ξ(dx)=h(x)dx on [0,∞) satisfying 0≤h(x)≤f_X(x) almost everywhere and ∫₀∞h(x)dx=α, where M(ξ;β₀,β₁)=∫₀∞exp(β₀+β₁x)(1,x)ᵀ(1,x)ξ(dx). Classical optimal design, allowing arbitrary probability measures on [0,∞) without the density bound, assigns equal mass to 0 and −2/β₁. Is it true, for every such fixed λ, β₀, and β₁, that the probability measures ξ*α/α converge weakly as α↓0 to (δ₀+δ_{−2/β₁})/2, where δ_t denotes unit point mass at t and weak convergence means convergence of integrals against every bounded continuous function on [0,∞)?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 3, Example 3.1 (exponential distribution); quote: "When the subsampling proportion α goes to zero, the locally D-optimal subsampling design apparently tends to its counterpart in classical optimal design theory which assigns equal weight 1/2…](https://arxiv.org/abs/2403.18432)

## Result

For any fixed disjoint neighborhoods of $0,2$, the deficit $2-s$ has a strictly positive infimum on their complement in $[0,\infty)$ by its strict zeros and its positive limit at infinity. Consequently no mass escapes to infinity as $\alpha\downarrow0$, and every subsequential weak limit is $w\delta_0+(1-w)\delta_2$. Bounded continuous matrix entries preserve the limiting determinant. At such a measure the determinant is $4e^{-2}w(1-w)$, and comparison with $e^{-2}$ gives $w=1/2$. Hence every sequence $\alpha\to0$ converges to the specified probability. Transport back to $x$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
