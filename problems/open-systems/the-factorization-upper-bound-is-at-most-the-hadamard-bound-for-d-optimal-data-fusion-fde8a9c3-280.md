# The factorization upper bound is at most the Hadamard bound for D-optimal data fusion

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-factorization-upper-bound-is-at-most-the-hadamard-bound-for-d-optimal-data-fusion-fde8a9c3-280.md)

**Independently checked answer**

## Original problem

Let p,m,q,s be positive integers with q≥m and 1≤k:=s−q<p. Let G∈R^{p×m} and H∈R^{q×m}, with B:=HᵀH positive definite. The Data-Fusion problem maximizes log det(B+GᵀDiag(x)G) over x∈{0,1}^p with ∑ᵢxᵢ=k. Put C:=I_p+GB⁻¹Gᵀ, let d₁≥⋯≥d_p be its diagonal entries in decreasing order, and choose a Cholesky factor Ψ with ΨΨᵀ=C; write ψᵢᵀ for row i of Ψ. Define z_H:=log det B+∑_{i=1}^k log d_i and z_Γ:=log det B+max{Γ_k(∑_{i=1}^p z_iψ_iψ_iᵀ): ∑_{i=1}^p z_i=k, 0≤z_i≤1}. For a p×p positive semidefinite matrix X with eigenvalues λ₁≥⋯≥λ_p≥0, Γ_k(X):=∑_{i=1}^j log λ_i+(k−j)log((∑_{i=j+1}^p λ_i)/(k−j)), where j is the unique integer 0≤j<k satisfying λ_j>(∑_{i=j+1}^p λ_i)/(k−j)≥λ_{j+1}, with λ₀=+∞ and log 0=−∞. Equality z_Γ=z_H is known when k=1. Does z_Γ≤z_H hold for every such p,m,q,s,G,H?

[Section 3.3, Duality and variable fixing](https://arxiv.org/abs/2309.00117v2)

## Result

Ponte–Fampa–Lee, [arXiv:2309.00117v2, §3.4.1, Conjecture 23](https://arxiv.org/pdf/2309.00117v2#page=16) (v1 Conjecture 21). For every data-fusion instance with $B=H^{\mathsf T}H\succ0$ and $1\le k=s-q<p$, their unscaled factorization upper bound satisfies $z_\Gamma\le z_H$. The conclusion extends to arbitrary positive-semidefinite Gram matrices with positive diagonal. If the $k$ largest Gram diagonal entries have a strict cutoff, equality holds precisely when the corresponding principal block is diagonal.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
