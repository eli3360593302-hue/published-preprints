# Expected maximum percentage drawdown has nonconvex sublevels

[Research question card](../../../problems/open-systems/expected-maximum-percentage-drawdown-has-nonconvex-sublevels-c81c7c26-c69.md)

## Original problem

For every original n-dimensional joint return law with i.i.d. trials over time, positive initial wealth and legal fixed weight vectors K, horizon N and 0<ε<1, is the set {K:E[max_{l≤k}(V(l)−V(k))/V(l)]≤ε} convex?

V(k+1)=(1+K·X(k))V(k); K≥0, sum K≤1, and survival in the closed support. Any finite law with strictly positive wealth is allowed. Temporal iid, not cross-asset independence.

[§IV, Conjecture 1 following Fig. 7, with §I admissibility and §III original percentage drawdown; thesis §3.3.1 stronger polytope wording](https://arxiv.org/pdf/1710.01787v1#page=6)

## Result

For each portfolio the per-period gross multiplier has three equiprobable values $G,u,v$, with $G\ge1$, $u,v\in(0,1)$. For any three-step path the complementary drawdown is the minimum of $1$ and all products on nonempty consecutive subintervals. Form the baseline by turning every gain factor $G$ into $1$. Its complementary drawdown is the product of all modified multipliers. The actual value equals that baseline except for paths with a single gain between two losses. To see this, if the loss positions form a consecutive run, its product is attainable without any gain; no subinterval could do better than that product because adding gains or omitting losses only increases it. This covers every path except those of the form $x,G,y$ with $x,y\in\{u,v\}$. On such a path the actual complementary drawdown is $\min(x,y,Gxy)$, compared with $xy$ in the baseline. Independence and equiprobability give
$$
\mathbb E D
=1-\left(\frac{1+u+v}{3}\right)^3
-\frac1{27}\sum_{x,y\in\{u,v\}}
\left[\min(x,y,Gxy)-xy\right],
$$
where the sum is over the two individually labelled loss states on each side. The formula remains valid when $G=1$, because the correction then vanishes. Substitution gives
$$
\begin{array}{c|ccc|c}
K & G &u & v &\mathbb E D(K)\\\hline
K_1 &1 &1/12&11/12&19/27\\
K_2 &5/2 &5/12&1/2&32917/46656\\
(K_1+K_2)/2 &7/4&1/4&17/24&263905/373248 .
\end{array}
$$
At $\varepsilon=353/500$, the signed margins $\mathbb E D-\varepsilon$ are $-31/13500$, $-2767/5832000$, and $48989/46656000$, respectively. Thus the midpoint violates the constraint while both endpoints satisfy it strictly. This disproves the source's Conjecture 1 and the stronger convex-polytope wording in [Hsieh's dissertation, §3.3.1](https://asset.library.wisc.edu/1711.dl/TD2KRX5JSZAGB84/R/file-19c6d.pdf#page=60) by one witness.

## Proof and verification

**Scope.** Hsieh–Barmish arXiv:1710.01787v1 §IV Conjecture 1 的原复利固定组合、逐期独立同分布、最大百分比回撤及长仓现金预算。两个风险资产、三步、三原子即有严格反例。两步以内则普适凸。该反例同时否定同一问题在 2019 学位论文 §3.3.1 所加的凸多面体要求。

## A three-period witness

[Hsieh and Barmish, *On Kelly Betting: Some Limitations*, §IV Conjecture 1](https://arxiv.org/pdf/1710.01787v1#page=6), ask if \(\{K:\mathbb E D(K)\le\varepsilon\}\) is convex within the original feasible portfolios. Here \(D(K)=\max_{0\le l\le k\le N}(1-V(k)/V(l))\) and \(V(k+1)=(1+K^\top X(k))V(k)\). The support set for \(X\) is allowed to be a finite joint law. Use \(N=3\), \(V(0)=1\), and draw each row independently and uniformly over time:
$$
\begin{array}{c|cc}
 & 1+X_1 & 1+X_2\\\hline
 \mathrm{G} & 1 & 5/2\\
 \mathrm{A} & 1/12 & 5/12\\
 \mathrm{B} & 11/12 & 1/2
\end{array}
$$
Take \(K_1=(1,0)\), \(K_2=(0,1)\), and their midpoint. Each invests unit total capital long-only. Every asset gross return is at least \(1/12\); every portfolio considered and every point between the endpoints therefore has positive wealth on all sample paths.

For each portfolio the per-period gross multiplier has three equiprobable values \(G,u,v\), with \(G\ge1\), \(u,v\in(0,1)\). For any three-step path the complementary drawdown is the minimum of \(1\) and all products on nonempty consecutive subintervals. Form the baseline by turning every gain factor \(G\) into \(1\). Its complementary drawdown is the product of all modified multipliers. The actual value equals that baseline except for paths with a single gain between two losses. To see this, if the loss positions form a consecutive run, its product is attainable without any gain; no subinterval could do better than that product because adding gains or omitting losses only increases it. This covers every path except those of the form \(x,G,y\) with \(x,y\in\{u,v\}\). On such a path the actual complementary drawdown is \(\min(x,y,Gxy)\), compared with \(xy\) in the baseline. Independence and equiprobability give
$$
\mathbb E D
=1-\left(\frac{1+u+v}{3}\right)^3
-\frac1{27}\sum_{x,y\in\{u,v\}}
\left[\min(x,y,Gxy)-xy\right],
$$
where the sum is over the two individually labelled loss states on each side. The formula remains valid when \(G=1\), because the correction then vanishes. Substitution gives
$$
\begin{array}{c|ccc|c}
K & G &u & v &\mathbb E D(K)\\\hline
K_1 &1 &1/12&11/12&19/27\\
K_2 &5/2 &5/12&1/2&32917/46656\\
(K_1+K_2)/2 &7/4&1/4&17/24&263905/373248 .
\end{array}
$$
At \(\varepsilon=353/500\), the signed margins \(\mathbb E D-\varepsilon\) are \(-31/13500\), \(-2767/5832000\), and \(48989/46656000\), respectively. Thus the midpoint violates the constraint while both endpoints satisfy it strictly. This disproves the source's Conjecture 1 and the stronger convex-polytope wording in [Hsieh's dissertation, §3.3.1](https://asset.library.wisc.edu/1711.dl/TD2KRX5JSZAGB84/R/file-19c6d.pdf#page=60) by one witness.

If positive arithmetic expected return of each risky asset is desired, replace the one-step law by the above law with probability \(1-10^{-4}\), and the common gross-return vector \((5000,5000)\) with probability \(10^{-4}\), independently across time. Both expected gross returns now exceed one. A coupling to the original three observations changes each expected drawdown by at most \(1-(1-10^{-4})^3<3\cdot10^{-4}\), since \(D\in[0,1]\) for these positive wealth paths. All three strict signs at the same \(\varepsilon\) are preserved.

## Why three steps are required

For \(N\le2\), let \(L_i(K)=(-K^\top X(i))_+\). A loss factor may be zero wealth on the survival boundary; use the continuous extension from positive wealth, which equals drawdown one if wealth ever reaches zero. At \(N=1\), \(D=L_0\). At \(N=2\), the consecutive loss run identity gives \(1-D=(1-L_0)(1-L_1)\) pathwise: if both returns are losses the two-step product is the minimum, and if one is a gain the other return alone is the worst drop. Hence, writing \(m(K)=\mathbb E L_0(K)\in[0,1]\), the two-step mean is \(1-(1-m(K))^2\). The function \(m(K)\) is convex and the scalar map \(1-(1-m)^2\) is increasing on \([0,1]\). Both horizons thus have convex sublevels. Three periods allow the intervening gain to alter which interval produces the largest loss.

## Exact reproduction and closest scope

The table can also be computed directly from the definition with no path categorization:

    from fractions import Fraction as F
    from itertools import product

    gross = [(F(1), F(5,2)), (F(1,12), F(5,12)), (F(11,12), F(1,2))]
    for weight in (F(1), F(0), F(1,2)):
        per_period = [weight*a + (1-weight)*b for a, b in gross]
        total = F(0)
        for path in product(range(3), repeat=3):
            wealth = [F(1)]
            for state in path:
                wealth.append(wealth[-1]*per_period[state])
            total += max(1-wealth[k]/wealth[l] for l in range(4) for k in range(l,4))
        print(total/27)

The source's Lemma 4.1 and [Hsieh, arXiv:2202.03858 §6.2, Lemma 6.1](https://arxiv.org/pdf/2202.03858#page=23) give convex sets for the expected logarithm of the complementary drawdown. The witness uses the untransformed expectation. [Chekhlov–Uryasev–Zabarankin](https://www.math.columbia.edu/~chekhlov/ChekhlovUryasevZabarankin--03-2004.pdf) develop convex optimization for drawdowns in uncompounded cumulative returns. The separate probability question (Conjecture 2), distinguishable already in one period by classical value-at-risk aggregation examples such as [Artzner–Delbaen–Eber–Heath, §3.3](https://www.planchet.net/EXT/ISFA/1226.nsf/0/0bd2345fdff664eec1256e16004ff688/%24FILE/Coherent%20Measures%20of%20Risk.pdf), does not account for the expected-drawdown nonconvexity shown here.
