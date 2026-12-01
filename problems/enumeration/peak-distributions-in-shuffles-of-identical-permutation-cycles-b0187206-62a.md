# Peak distributions in shuffles of identical permutation cycles

[Read the full proof](../../proof-notes/2026-12-01/enumeration/peak-distributions-in-shuffles-of-identical-permutation-cycles-b0187206-62a.md)

**Independently checked answer**

## Original problem

Give the exact ordinary peak-number distribution of shuffles-by-cycle of two identical order-isomorphic copies of every n-cycle sigma, in the sense of a closed explicit analogue of Theorem 1.12.

pi in S_{2n} whose two cycles standardize to sigma, uncolored unordered cycles, ordinary interior one-line peaks. Do not substitute all conjugacy class type (n,n) or the ordinary one-line shuffle of two cycles. Arbitrary n and sigma. General k is extra only.

[§5 Final remarks penultimate paragraph explicitly asks for ordinary peak-number counterpart to Theorem 1.12; §1 Def.1.1 & 1.8 and Thms 1.11/1.12 give underlying class.](https://arxiv.org/html/2611.15723v1#S5)

## Result

Peak distributions in shuffles of identical permutation cycles.

Let $\sigma\in S_n$ be an $n$-cycle and let $r=\operatorname{pk}(\sigma)$ be the number of ordinary interior peaks in its one-line form. For $k\geq1$, put $N=nk$ and let

$$
P_{n,r,k}(y)=\sum_{\pi\in\shuffle_c(\sigma^k)}y^{\operatorname{pk}(\pi)}.
$$

This only depends on $n,r,k$. Introduce

$$
A_m=[t^m]\frac{2\cdot4^r\,t^{r+1}(1+t)^{n-1-2r}}{(1-t)^{n+1}},\qquad
H_k(A)=[u^k]\left(\frac{1+u}{1-u}\right)^{A/2}.
$$

All $A_m$ are nonnegative even integers. With $z(t)=4t/(1+t)^2$, the exact specialization is

$$
\frac{(1+t)^{N+1}}{2(1-t)^{N+1}}\,z(t)P_{n,r,k}(z(t))
=\sum_{m\geq0} t^m H_k(A_m).
\tag{1}
$$

In particular, for $1\leq d\leq \lfloor (N+1)/2\rfloor$,

$$
[y^{d-1}]P_{n,r,k}(y)=\frac{2}{4^d}
[t^d]\,(1-t)^{N+2}(1+t)^{2d-N-2}
\sum_{m=0}^d H_k(A_m)t^m.
\tag{2}
$$

Other coefficients are zero. These are finite binomial formulas since for $A=2a>0$,

$$
H_k(2a)=\sum_{j=0}^{\min(a,k)}\binom aj\binom{a+k-j-1}{k-j},
$$

and $H_k(0)=0$ when $k>0$. In the original two-cycle case $H_2(A)=A^2/2$. Equivalently, the peak counting polynomial for two identical cycles is exactly one-half the peak counting polynomial for ordinary shuffles of their two disjoint one-line copies. For example, the identical two-cycle law for $\sigma=21$ is $1+2y$, the three-cycle law at $r=0$ is $1+6y+3y^2$, and at $r=1$ it is $4y+6y^2$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
