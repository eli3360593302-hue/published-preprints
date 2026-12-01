# A strict gap between preordering and quadratic-module constants

**Independently checked answer**

## Original problem

For every even integer n>=2, let g_i=x_i-x_i^2 for i=1,...,n. Define C_{n,n} to be the smallest real C such that x_1\cdots x_n+C belongs to the degree-n truncated quadratic module M_{n,n}(g):={\sigma_0+\sum_{i=1}^n\sigma_i g_i: \sigma_0,\sigma_1,...,\sigma_n are sums of squares, deg \sigma_0<=n, and deg \sigma_i<=n-2}. Define C_{n,n}^{pre} to be the smallest real C such that x_1\cdots x_n+C belongs to the degree-n truncated preordering T_{n,n}(g):={\sum_{S\subseteq[n]}\sigma_S\prod_{i\in S}g_i: \sigma_S are sums of squares and deg(\sigma_S\prod_{i\in S}g_i)<=n for every S}. Is C_{n,n}^{pre}=C_{n,n} for every even n>=2?

[Section (open question)](https://arxiv.org/abs/2605.31169)

## Result

Use the Chebyshev polynomial $T_k$ of the first kind and take

$$
p(s)=\frac{T_k((d+1-2s)/(d-1))}{T_k((d+1)/(d-1))},
 \qquad k=\lfloor d/2\rfloor.
$$

The numerator has absolute value at most 1 for $1\le s\le d$. At $d=4096$ and $k=2048$, put $r=(\sqrt d+1)/(\sqrt d-1)=65/63$. The usual identities $T_k(\cos\theta)=\cos(k\theta)$ and $T_k((r+r^{-1})/2)=(r^k+r^{-k})/2$ follow from the recurrence $T_{j+1}=2tT_j-T_{j-1}$. Here the denominator equals $(r^k+r^{-k})/2$. Since $r>1+1/32$, the binomial theorem gives $r^{32}>2$, hence $r^{2048}>2^{64}$ and the denominator exceeds $2^{63}$. We can take $h=2^{-126}$. This proves the claimed preordering upper bound with exact rational $p$ and $h$. For general $d$, the same method bounds $C_{2d,2d}^{\rm pre}$ by $8[(\sqrt d-1)/(\sqrt d+1)]^{2\lfloor d/2\rfloor}$ whenever the resulting $h\le1$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
