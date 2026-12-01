# Exact arithmetic criterion for a minimal distance centre of a semi-fast series

[Read the full proof](../../proof-notes/2026-12-01/open-systems/exact-arithmetic-criterion-for-a-minimal-distance-centre-of-a-semi-fast-series-fbc616db-685.md)

**Independently checked answer**

## Original problem

Characterize the semi-fast sequences (α_p,M_p) for which the achievement set E has minimal center of distances C(E)={0}∪{α_p:p≥1}.

α_p>0 strictly decreasing to 0 with integer multiplicities M_p≥1 and α_p>∑_{j>p}M_jα_j. C(E) consists of r≥0 realizable from each x∈E by a partner y∈E at distance r.

[Piotr Nowakowski and Franciszek Prus-Wiśniowski, Problem7, after Thm5; definitions pp.2–3](https://arxiv.org/abs/2608.14395v1)

## Result

It remains to decide which finite-support candidates survive, without quantifying over E. Every y in E has a prefix in F_n at distance at most T_n. By the semi-fast inequality at n+1, T_n<B_n, and B_n tends to zero by summability. If (1) holds, x=A_n(u) itself belongs to E. Neither x+r nor x-r can belong to E, because all its members are within B_n of F_n. Conversely suppose r is excluded. Choose x in E with neither x+r nor x-r in E. The set E is compact, by uniform convergence of the digit series on the compact product of finite digit sets. Hence delta := min{dist(x+r,E),dist(x-r,E)}>0. The prefix x_n of x satisfies |x-x_n|<=T_n, and F_n is contained in E. Thus both distances dist(x_n+r,F_n) and dist(x_n-r,F_n) are at least delta-T_n. Choose n>=k large enough that B_n+T_n<delta. Its prefix tuple satisfies (1). This proves the criterion and the certificate claim, including nonzero radii arbitrarily close to a forced one.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
