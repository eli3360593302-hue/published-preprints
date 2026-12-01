# The factorization upper bound is at most the Hadamard bound for D-optimal data fusion

[Research question card](../../../problems/open-systems/the-factorization-upper-bound-is-at-most-the-hadamard-bound-for-d-optimal-data-fusion-fde8a9c3-280.md)

## Original problem

Let p,m,q,s be positive integers with q≥m and 1≤k:=s−q<p. Let G∈R^{p×m} and H∈R^{q×m}, with B:=HᵀH positive definite. The Data-Fusion problem maximizes log det(B+GᵀDiag(x)G) over x∈{0,1}^p with ∑ᵢxᵢ=k. Put C:=I_p+GB⁻¹Gᵀ, let d₁≥⋯≥d_p be its diagonal entries in decreasing order, and choose a Cholesky factor Ψ with ΨΨᵀ=C; write ψᵢᵀ for row i of Ψ. Define z_H:=log det B+∑_{i=1}^k log d_i and z_Γ:=log det B+max{Γ_k(∑_{i=1}^p z_iψ_iψ_iᵀ): ∑_{i=1}^p z_i=k, 0≤z_i≤1}. For a p×p positive semidefinite matrix X with eigenvalues λ₁≥⋯≥λ_p≥0, Γ_k(X):=∑_{i=1}^j log λ_i+(k−j)log((∑_{i=j+1}^p λ_i)/(k−j)), where j is the unique integer 0≤j<k satisfying λ_j>(∑_{i=j+1}^p λ_i)/(k−j)≥λ_{j+1}, with λ₀=+∞ and log 0=−∞. Equality z_Γ=z_H is known when k=1. Does z_Γ≤z_H hold for every such p,m,q,s,G,H?

[Section 3.3, Duality and variable fixing](https://arxiv.org/abs/2309.00117v2)

## Result

Ponte–Fampa–Lee, [arXiv:2309.00117v2, §3.4.1, Conjecture 23](https://arxiv.org/pdf/2309.00117v2#page=16) (v1 Conjecture 21). For every data-fusion instance with $B=H^{\mathsf T}H\succ0$ and $1\le k=s-q<p$, their unscaled factorization upper bound satisfies $z_\Gamma\le z_H$. The conclusion extends to arbitrary positive-semidefinite Gram matrices with positive diagonal. If the $k$ largest Gram diagonal entries have a strict cutoff, equality holds precisely when the corresponding principal block is diagonal.

## Proof and verification

**Scope.** Ponte–Fampa–Lee, [arXiv:2309.00117v2, §3.4.1, Conjecture 23](https://arxiv.org/pdf/2309.00117v2#page=16) (v1 Conjecture 21). For every data-fusion instance with $B=H^{\mathsf T}H\succ0$ and $1\le k=s-q<p$, their unscaled factorization upper bound satisfies $z_\Gamma\le z_H$. The conclusion extends to arbitrary positive-semidefinite Gram matrices with positive diagonal. If the $k$ largest Gram diagonal entries have a strict cutoff, equality holds precisely when the corresponding principal block is diagonal.

## Reduction to the diagonal Gram matrix

Let $C=I_p+GB^{-1}G^{\mathsf T}=\Psi\Psi^{\mathsf T}$ and index the rows so that $d_i=C_{ii}$ obey $d_1\ge\cdots\ge d_p>0$. Fix any feasible $z\in[0,1]^p$ with $\sum_i z_i=k$. Write $Z=\operatorname{diag}(z)$. The matrices $\Psi^{\mathsf T}Z\Psi$ and $Z^{1/2} C Z^{1/2}$ share all eigenvalues, since they are the two square Gram matrices of $Z^{1/2}\Psi$. The diagonal of the second matrix is $y_i=z_i d_i$.

The source Proposition 3 gives concavity of $\Gamma_k$, and its spectral definition gives orthogonal invariance. Averaging conjugations of $Z^{1/2}CZ^{1/2}$ by all diagonal sign matrices deletes its off-diagonal entries. Concavity therefore gives
$$
\Gamma_k(\Psi^{\mathsf T}Z\Psi)
=\Gamma_k(Z^{1/2}CZ^{1/2})
\le \Gamma_k(\operatorname{diag}(y)).
$$
In particular, it is the diagonal in the row Gram representation, rather than the diagonal of $\Psi^{\mathsf T}Z\Psi$, that equals $z_i d_i$.

## The capped-simplex scalar inequality

Arrange the $y_i$ in decreasing order as $y^\downarrow$. Its support has size at least $k$ because $\sum_i z_i=k$ and $z_i\le1$. Let $j$ and $m$ be the source water-filling index and level:
$$
m=\frac{\sum_{i>j}y_i^\downarrow}{k-j},\qquad
y_j^\downarrow>m\ge y_{j+1}^\downarrow .
$$
At $j=0$ use the convention $y_0^\downarrow=+\infty$. Define the decreasing length-$p$ vector
$$
\mu=(y_1^\downarrow,\ldots,y_j^\downarrow,\underbrace{m,\ldots,m}_{k-j},0,\ldots,0).
$$
This vector majorizes $y^\downarrow$. The prefixes agree through $j$. Between $j+1$ and $k$, each replaced entry is at least the corresponding old one. At $k$ the sum of $\mu$ already equals the full sum of $y^\downarrow$, and the remaining entries are zero. The first $k$ entries are positive, and $\Gamma_k(\operatorname{diag} y)=\sum_{i=1}^k\log\mu_i$.

Choose $\beta_i=1/d_{\min(i,k)}$, a nondecreasing sequence. Summation by parts on the majorization inequalities gives $\sum_i\beta_i\mu_i\le\sum_i\beta_i y_i^\downarrow$. The rearrangement inequality gives $\sum_i\beta_i y_i^\downarrow\le\sum_i\beta_i y_i$. Finally, $d_i\beta_i=1$ for $i\le k$ and $d_i\beta_i\le1$ for $i>k$. Consequently
$$
\sum_{i=1}^k\frac{\mu_i}{d_i}
\le \sum_{i=1}^p\beta_i z_i d_i
\le \sum_{i=1}^p z_i
=k.
$$
Applying $\log t\le t-1$ to each $\mu_i/d_i$ proves
$$
\Gamma_k(\Psi^{\mathsf T}Z\Psi)\le \sum_{i=1}^k\log d_i .
$$
This is pointwise on the original capped simplex. Adding $\log\det B$ and maximizing proves Conjecture 23.

## Equality when the diagonal cutoff is strict

If $d_k>d_{k+1}$, equality in the pointwise bound requires $\sum_i\beta_i z_i d_i=k$, forcing $z_i=0$ for $i>k$ and $z_i=1$ for all $i\le k$. For this selection, $Z^{1/2}CZ^{1/2}$ has the $k$ positive eigenvalues of $C_{[k],[k]}$. By the definition of $\Gamma_k$, its value is $\log\det C_{[k],[k]}$. Hadamard's inequality gives equality with $\sum_{i=1}^k\log d_i$ precisely when that principal matrix is diagonal. There is a maximizer: the capped simplex is compact, the selected row Gram matrix has rank at least $k$ at every feasible $z$ since $C$ is positive definite, and the water-filled value is continuous on the region of rank at least $k$. This proves the stated characterization of equality of the optimized bounds in the original data-fusion model. The conjecture allows ties, which the pointwise proof covers directly.

## Closest sources

The original Proposition 3 supplies concavity, while its Theorem 22 bounds the difference by a potentially positive term. The authors' [comparison of MESP and D-optimal bounds, arXiv:2511.04350v3, §3.3.2](https://arxiv.org/html/2511.04350v3#S3.SS3.SSS2) gives the Hadamard/complementary-diagonal identification under transfer, a different comparison. Their [2026 ADMM paper](https://doi.org/10.1007/s10589-026-00816-x) studies implementation, and [arXiv:2611.31593v1](https://arxiv.org/abs/2611.31593v1) compares augmented factorization and spectral bounds. The exact-source, successor and diagonal-bound searches did not locate the stated $\Gamma$ versus Hadamard order. The additional proof step here is the reciprocal weighting at the $k$th largest Gram diagonal, which combines water filling and the budget $\sum z_i=k$ in one scalar bound.
