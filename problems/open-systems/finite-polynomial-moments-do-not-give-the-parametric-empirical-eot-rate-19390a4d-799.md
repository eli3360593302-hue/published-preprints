# Finite polynomial moments do not give the parametric empirical EOT rate

[Read the full proof](../../proof-notes/2026-12-01/open-systems/finite-polynomial-moments-do-not-give-the-parametric-empirical-eot-rate-19390a4d-799.md)

**Independently checked answer**

## Original problem

Fix an entropic regularization parameter ε>0. Let μ and ν be population probability measures, and let c be a non-negative cost satisfying c(x,y) ≤ κ(||x||^p + ||y||^p) for some exponent p and some κ>0. Suppose that, for some δ>0, ∫||x||^(2p+δ) dμ(x)<∞ and ∫||y||^(2p+δ) dν(y)<∞. For EOT defined by T_{c,ε}(μ,ν)=inf over couplings π of μ and ν of [∫c dπ + ε KL(π||μ⊗ν)], do the empirical plug-in estimators T_{c,ε}(μ,ν̂_n), T_{c,ε}(μ̂_n,ν), and T_{c,ε}(μ̂_n,ν̂_n), formed from independent i.i.d. samples of size n from μ and ν, satisfy E|T̂_{c,ε,n}-T_{c,ε}(μ,ν)|=O(n^(-1/2)) as n→∞?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 7, Discussion; quote: "More specifically, based on the convergence behavior for empirical OT in unbounded settings (Fournier and Guillin, 2015; Staudt and Hundrieser, 2023), we conjecture for non-negative costs dominated by c(x,y) ≤ κ (∥x∥^p + ∥y∥^p) for some κ > 0 that finite moments of order 2p + δ for δ > 0 for the two population measures are sufficient to infer parametric convergence rates in n."](https://arxiv.org/abs/2306.13580)

## Result

The cost baseline is unchanged between $\bar P,P'$. Therefore (1)–(3), and the feasible comparison $T(\mu,\mu)\le\int c\,dP'+\varepsilon D(P'\|Q)$, imply after letting $\gamma\to0$ that

$$
\mathbb E T(\mu,\widehat\mu_n)-T(\mu,\mu)
 \ \ge\ 2j p_j(1-np_j/M_j)
       -\varepsilon p_j[\log M_j+6\log(1/p_j)+2].
$$

For $n_j=\lfloor e^{j/(8\varepsilon)}\rfloor$, $n_jp_j/M_j=o(1)$, $\varepsilon\log M_j=j/2+o(1)$, and $\log(1/p_j)=O(\log j)$. The lower bound is at least $j p_j$ for all sufficiently large $j$. Thus even the signed mean error multiplied by $\sqrt{n_j}$ diverges, and the expected absolute error is at least the same positive lower bound.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
