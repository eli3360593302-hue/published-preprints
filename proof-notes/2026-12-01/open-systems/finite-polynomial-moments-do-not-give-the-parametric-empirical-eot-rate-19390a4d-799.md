# Finite polynomial moments do not give the parametric empirical EOT rate

[Research question card](../../../problems/open-systems/finite-polynomial-moments-do-not-give-the-parametric-empirical-eot-rate-19390a4d-799.md)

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

## Proof and verification

Original public conjecture: Groppe–Hundrieser, [JMLR 25 (2024), 23-0856, §7 Discussion, p.31](https://www.jmlr.org/papers/volume25/23-0856/23-0856.pdf#page=31). It asks whether $c\ge0,\ c(x,y)\le\kappa(\|x\|^p+\|y\|^p)$ and both marginal moments of order $2p+\delta$ finite suffice for the expected absolute empirical EOT error to be $O(n^{-1/2})$. We disprove this for both one-sample directions and independent two-sample plug-in, at every fixed $\varepsilon>0$, with $p=1,\delta=1,\kappa=1$, equal marginals on $\mathbb R$, and a smooth symmetric nonnegative cost.

## Fixed marginal and cost

For every integer $j\ge2$, put $M_j=\lceil e^{j/(2\varepsilon)}\rceil$ distinct atoms in the interval $(j+1/4,j+3/4)$, making a set $G_j$. Give them equal probabilities $p_j/M_j$, where $p_j=j^{-5}/4$, and put the remaining probability at 0. Let $\mu$ be this fixed probability and $\mathcal S$ its support. It has finite third moment since $\sum_j p_j(j+1)^3<\infty$. Let $\rho:\mathbb R\to[0,\infty)$ be smooth, satisfy $0\le\rho(x)\le |x|$, and equal $x$ for $x\ge1$ (multiply $x$ by a smooth cutoff which vanishes on $x\le1/4$ and is one on $x\ge1$). For every positive atom $i$ choose a smooth bump $0\le\phi_i\le1$ taking value one at $i$, with compact support inside its shell interval, such that all bump supports are disjoint. The family is locally finite, so
$$
 c(x,y)=(\rho(x)+\rho(y))\left(1-\sum_{i\in\mathcal S\setminus\{0\}}\phi_i(x)\phi_i(y)\right)
$$
is smooth and symmetric, and $0\le c(x,y)\le |x|+|y|$. For atoms it has an additive baseline $\rho(x)+\rho(y)$ and a discount of $2\rho(i)$ on each diagonal cell $(i,i)$, also valid at 0 where the discount is zero.

Write $T(\nu,\eta)$ for the optimal value $\int c\,dP+\varepsilon D(P\|\nu\otimes\eta)$ over couplings $P$. For a random sample defining $\widehat\mu_n$, choose a coupling $P$ of $\mu,\widehat\mu_n$ within $\gamma>0$ of optimal. There are countably many samples so this choice is measurable. Its average $\bar P=\mathbb E P$ couples $\mu,\mu$. The log-sum inequality (joint convexity of relative entropy, here for countable distributions) gives
$$
 \mathbb E T(\mu,\widehat\mu_n)+\gamma
 \ \ge\ \int c\,d\bar P+\varepsilon D(\bar P\|\mu\otimes\mu). \tag{1}
$$
The finite first moment and product competitor bound the mean left-hand side. For each $i\in G_j$, the diagonal cell of $P$ is zero unless $i$ occurs in the sample, and is always at most $\mu_i=p_j/M_j$. Thus
$$
 \sum_{i\in G_j}\bar P_{ii}\le p_j\, n\, p_j/M_j. \tag{2}
$$

## Restore one shell at quantified entropy cost

Fix a shell $G=G_j$ of mass $p=p_j$. Let $d=\bar P(G,G^c)=\bar P(G^c,G)\le p$. Remove all cells meeting $G$, a mass $m=p+d$, and put $\mu_i$ back on each diagonal $(i,i)$ for $i\in G$. On $G^c\times G^c$, keep every previous cell and add the product of the off-shell row and column deficits divided by $d$ (zero if $d=0$). Its added mass is $d$. The new $P'$ has both marginals $\mu$, since these deficits are $r_x=\bar P(x,G)$, $s_y=\bar P(G,y)$ and each vector sums to $d$. It increases the discount in $G$ by at least $2j(p-\sum_{i\in G}\bar P_{ii})$ and can only add discount elsewhere.

Put $Q=\mu\otimes\mu$. On the event meeting $G$ and its complement decompose $\bar P=mP_E+(1-m)P_{E^c}$ into conditional probabilities of disjoint support. Then
$$
 D(\bar P\|Q)
 =mD(P_E\|Q)+(1-m)D(P_{E^c}\|Q)-H_2(m)
 \ge (1-m)D(P_{E^c}\|Q)-H_2(m),
$$
where $H_2$ is binary entropy in nats. By convexity the entropy of $P'$ is at most $(1-m)D(P_{E^c}\|Q)+p\log(M_j/p^2)+2d\log(1/d)$. In detail, the diagonal shell component, normalized to probability, is uniform on $M_j$ cells of $Q$-mass $p^2/M_j^2$ each. The added normalized off-shell product has each marginal's density relative to $\mu$ at most $1/d$, which bounds its relative entropy by $2\log(1/d)$. Terms of zero weight vanish. Consequently
$$
 D(P'\|Q)-D(\bar P\|Q)\ \le\ p\log M_j+6p\log(1/p)+2p. \tag{3}
$$
Here $m\le2p$, $m\ge p$, $H_2(m)\le m\log(1/m)+m$, and $d\log(1/d)\le p\log(1/p)$ since $p<e^{-1}$.

The cost baseline is unchanged between $\bar P,P'$. Therefore (1)–(3), and the feasible comparison $T(\mu,\mu)\le\int c\,dP'+\varepsilon D(P'\|Q)$, imply after letting $\gamma\to0$ that
$$
 \mathbb E T(\mu,\widehat\mu_n)-T(\mu,\mu)
 \ \ge\ 2j p_j(1-np_j/M_j)
       -\varepsilon p_j[\log M_j+6\log(1/p_j)+2].
$$
For $n_j=\lfloor e^{j/(8\varepsilon)}\rfloor$, $n_jp_j/M_j=o(1)$, $\varepsilon\log M_j=j/2+o(1)$, and $\log(1/p_j)=O(\log j)$. The lower bound is at least $j p_j$ for all sufficiently large $j$. Thus even the signed mean error multiplied by $\sqrt{n_j}$ diverges, and the expected absolute error is at least the same positive lower bound.

Symmetry gives the other one-sample direction. For two independent empirical measures, condition on the second and use the same averaging and log-sum argument on the first: the mean of the first empirical measure given the second is $\mu$, so $\mathbb E[T(\widehat\mu_n,\widehat\mu_n')\mid\widehat\mu_n']\ge T(\mu,\widehat\mu_n')$. Integrability again follows from the additive envelope and the product competitor. The same lower bound applies to the signed and absolute two-sample errors.

## Exact scope and antecedents

The JMLR conjecture in §7 gives the polynomial envelope and moment assumptions, without a quantitative restriction on growth of derivatives or cost complexity. The smooth bumps satisfy that envelope but can oscillate at arbitrarily fine scales in distant shells. The construction proves no failure for a prescribed Euclidean norm cost. The cited Staudt–Hundrieser theorem concerns unregularized OT, and the same paper’s bounded-cost estimates impose entropy controls, which do not operationally contain these growing shells. [Mena–Niles-Weed (2019)](https://arxiv.org/abs/1905.11882) uses squared Euclidean cost and subgaussian measures. [Hundrieser–Klatt–Munk (2024)](https://doi.org/10.1214/23-AAP1951) studies countable spaces with additional summability conditions. [ArXiv:2610.14562](https://arxiv.org/abs/2610.14562), the newest directly matching citation title found in the card’s list, treats a regularized Gromov–Wasserstein problem and states distinct assumptions.
