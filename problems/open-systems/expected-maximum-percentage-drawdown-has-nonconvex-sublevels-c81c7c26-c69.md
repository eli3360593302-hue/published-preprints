# Expected maximum percentage drawdown has nonconvex sublevels

[Read the full proof](../../proof-notes/2026-12-01/open-systems/expected-maximum-percentage-drawdown-has-nonconvex-sublevels-c81c7c26-c69.md)

**Independently checked answer**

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

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
