# Kendall-law recovery reduces to an oscillating infinite-endpoint tail

**Partial progress**

## Original problem

Fix an integer d >= 3. Let P_{W_d} be the set of probability measures gamma on [0,infinity) such that gamma({0})=0 and integral_{[0,1]}(1-r)^{d-1} dgamma(r)=1/2. For gamma in P_{W_d}, define its normalized d-dimensional Archimedean generator by psi_gamma(z)=(W_d gamma)(z)=integral_{[0,infinity)}(1-rz)_+^{d-1} dgamma(r) for z>0, where a_+=max(a,0), and define its pseudo-inverse by phi_gamma(t)=inf{z in [0,infinity): psi_gamma(z)=t} for t in [0,1]. The induced Archimedean copula has Kendall distribution function F_gamma(t)=gamma([0,1/phi_gamma(t)]) for t in [0,1]. Is the map gamma -> F_gamma from P_{W_d} into functions [0,1] -> [0,1] injective; that is, does F_gamma=F_eta on [0,1] imply gamma=eta for all gamma,eta in P_{W_d}? A positive answer would prove that, for this fixed d, two d-dimensional Archimedean copulas are identical if and only if their Kendall distribution functions coincide.

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Remark 5.6; quote: "More importantly, the (probably most) famous conjecture in the context of copulas, saying that for every fixed d ≥ 3 two Archimedean copulas C, D ∈ C^d_ar are identical if, and only if their Kendall distribution functions coincide (see \[7\] and \[8\]) would follow if it could be shown that the mapping assigning each Williamson measure γ the function F_γ : I → I, defined by F_γ(t) = γ(\[0, 1/φ_γ(t)\]) is injective, where φ_γ denotes the pseudo-inverse of the generator ψ = W_d γ."](https://arxiv.org/abs/2210.11868)

## Result

Let $R=1/X$ when $X$ has Williamson measure $\gamma$, write $m=d-1$, and use $\psi(s)=\mathbb E(1-s/R)_+^m$. The random variable $R$ is finite and positive almost surely. For $u\in(0,1)$ let $r(u)$ be the unique positive inverse of $\psi$, and put $t(u)=-\log r(u)$. The function $\psi$ is continuous and is strictly decreasing from 1 to 0 up to the upper endpoint $r_*=\operatorname{ess\,sup} R$, which may be infinite. This follows by dominated convergence and, whenever $0\le s<s'<r_*$, by the pointwise inequality on $\{R>s'\}$, which has positive probability. Thus $t$ is continuous and increasing on $(0,1)$ and $t(1/2)=0$. Its limit at zero is $-\log r_*$.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
