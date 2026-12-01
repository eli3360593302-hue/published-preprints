# The checkerboard-forbidden binary shift has strictly larger entropy

**Mathematics checked, prior coverage under review**

## Original problem

Let q^(1),q^(2) in {0,1}^{[1,6]^2} be the patterns q^(1)=[[1,0,1,0,1,0],[0,1,0,1,0,1],[1,0,1,0,1,0],[0,1,0,1,0,1],[1,0,1,0,1,0],[0,1,0,1,0,1]] and q^(2)=[[1,0,0,1,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0],[1,0,0,1,0,0],[0,0,0,0,0,0],[0,0,0,0,0,0]]. For r in {q^(1),q^(2)}, let X_{\{r\}}={x in {0,1}^{Z^2}: no translate of r occurs in x}, and let h(X_{\{r\}}) denote its Z^2 topological entropy. Although these two patterns do not fall under the preceding conjecture requiring strict containment of agreement sets, prove or disprove h(X_{\{q^(1)\}})>h(X_{\{q^(2)\}}).

Patterns not covered by the source's conjecture requiring strict containment of agreement sets.

[Section 6.5, Higher dimensional SFTs](https://arxiv.org/abs/2409.09024)

## Result

For any anchor for which the anchor $j=i+(-1,-1)$ is valid, $j\in N$; its 25 common bits agree by checkerboard parity. The joint event $E=A_iA_j$ has probability $q=2^{-47}$. We need a *lower* bound on this same pair probability conditioned on avoidance of $R$. Split $R=R_0\sqcup R_1$ where the supports in $R_0$ miss $B_i\cup B_j$, and those in $R_1$ intersect it. Since every support in $R$ misses $B_i$, $R_1$ intersects only $B_j$ and has size at most $D$. For each $k\in R_1$, the two events $A_i,A_k$ depend on disjoint supports, and $\Pr(E A_k)\le p^2$. Dividing the conditional probability with the additional avoidance by $\Pr(\operatorname{av}(R_1)\mid\operatorname{av}(R_0))\le1$, then using independence from $R_0$ and (1) for the three supports, gives

$$
\Pr(E\mid\operatorname{av}(R))
 \ge q-\sum_{k\in R_1}\Pr(E A_k\mid\operatorname{av}(R_0))
 \ge q-240p^2.
$$

The denominator in (2) is at least $1-60x=1-120p$, by the conditional single-event bound. Therefore

$$
\Pr_{q_1}(A_i\mid\operatorname{av}(S))\le
 \frac{p-q+240p^2}{1-120p}
 =p-\frac{q-360p^2}{1-120p}
 \le a:=p-2^{-47}+360p^2. \tag{4}
$$

We used $q>360p^2$. On the exceptional first row or column of the anchor set, the general bound $x$ applies.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
