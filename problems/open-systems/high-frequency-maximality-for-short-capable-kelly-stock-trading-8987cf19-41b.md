# High-frequency maximality for short-capable Kelly stock trading

[Read the full proof](../../proof-notes/2026-12-01/open-systems/high-frequency-maximality-for-short-capable-kelly-stock-trading-8987cf19-41b.md)

**Independently checked answer**

## Original problem

For i.i.d. scalar stock returns with bounded support −1<X_min<0<X_max, E X≤0, no fees, holding n trades, and the survival interval K_n intersected with [−1,1], prove or disprove g_n^*≤g_1^* for every n≥1.

Source wealth multiplier 1+K(∏(1+X_j)−1); K_n=[−1/((1+X_max)^n−1),1/(1−(1+X_min)^n)]. Extended log at bankruptcy; constraints at actual updates as in source. Include non-atomic law touching survival boundary.

[§6.9.2 p.108, with §6.7 p.105 survival set, §6.8 optimal stock position and §6.9 cash-financing unit cap](https://asset.library.wisc.edu/1711.dl/TD2KRX5JSZAGB84/R/file-19c6d.pdf#page=117)

## Result

For strictness when $n\ge2$, if $A<1$ then the power function is strictly convex between $1$ and $B<1$, so the relevant moment inequality is strict. If $A=B=1$, equality of log growth would require $W_n(-q)=D_n$ almost surely by strictness of log Jensen. In this case $Y$ cannot be constant: a constant $Y<1$ and the optimal $a>0$ would give $D>1$ and $A<1$. Condition on the first $n-1$ returns and view the proposed almost sure equality as affine functions of the independent nonconstant $Y_n$. Equality of their constant terms requires $(1+a)D_{n-1}=1+q$ almost surely. This is impossible since $a>0$ and $D(Y)>0$ is a nonconstant function of $Y$, so the product of $n-1$ independent copies is nonconstant. One can see this by conditioning on all but its first factor. Hence every feasible weight at horizon $n\ge2$ is strictly worse; attainment gives strict inequality of optimal values.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
