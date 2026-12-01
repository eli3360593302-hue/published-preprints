# Pétréolle–Sokal–Zhu Conjecture 12.27

**Independently checked answer**

## Original problem

For every m>=1 and n>=0 and all formal indeterminates x_0,...,x_(m-1), c_0,c_1,..., the negative-type extended multivariate Eulerian tree polynomial P_n^(m)- (x,c) equals the m-Stieltjes–Rogers polynomial S_n^(m)(alpha) with alpha_(m+j+mk)=(k+1)c_k x_j (0<=j<m, k>=0), i.e. the period-m factorization of (12.7).

P_n counts the increasing multi-m-ary trees on n+1 vertices and has the source's level-weight definition. Each color-i edge has weight x_i, root edges have only color zero, common root c_0 factor is canceled in the original normalization. All formal c_L are independent. S_n is the original nonnegative excursion weighted by the stated alpha at the departure height of an m-fall. The empty count is S_0=P_0=1.

[https://arxiv.org/pdf/1807.03271v2#page=103](https://arxiv.org/pdf/1807.03271v2#page=103)

## Result

Consider one of the remaining $n-1$ groups starting at height $m(i+1)$. Write $d_s$ for the number of falls preceding the rise out of residue $s$, and $d=\sum_{s=0}^{m-1}d_s$. The quotient cannot increase before the last rise in the group. Thus the group is legal exactly when $d\le i+1$. Indeed, each fall uses one unit of the starting quotient, and every partial sum of the $d_s$ is at most $d$. The rises have legal nonnegative endpoints. After the last rise the physical height is $m(i+2-d)=m(j+1)$, where $j=i+1-d$. In particular $0\le j\le i+1$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
