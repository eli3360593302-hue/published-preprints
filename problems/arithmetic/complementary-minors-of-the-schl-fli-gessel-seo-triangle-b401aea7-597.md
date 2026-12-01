# Complementary minors of the Schläfli–Gessel–Seo triangle

**Partial progress**

## Original problem

Every minor of (P_{n,k}(a,b)) is coefficientwise nonnegative jointly in a,b.

P_0(x;a,b)=1, P_n=x∏_{j=1}^{n−1}(x+ja+(n−j)b) for n≥1; P_{n,k}=[x^k]P_n.

[Sokal 2105.05583v2 and Monatshefte Math. 200 §6 Conjecture 6.1a](https://link.springer.com/article/10.1007/s00605-022-01687-0)

## Result

Let $P_{0,0}=1$ and $P_{n,k}=[x^k]\,x\prod_{i=1}^{n-1}(x+ia+(n-i)b)$ for $n\ge 1$. Our ring is $\mathbb Z[a,b]$ with its coefficientwise order, denoted by $\succeq$. For each $k\ge0$ put

$$
X_k=(i a+(k-i)b)_{i=0}^{k},\qquad
H_k(z)=\prod_{x\in X_k}(1-xz)^{-1}.
$$

We set $h_d(X)=0$ at negative $d$. The sign-conjugate inverse of $P$ is

$$
M_{n,k}=[z^n]\,z^kH_k(z)=h_{n-k}(X_k).
\tag{1}
$$

In fact, Sokal's (6.2)–(6.3) give $\sum_nP_n(x)t^n/n!=\exp(xG(t))$, where $G$ has inverse $(e^{-bt}-e^{-at})/(a-b)$. The column EGFs of the sign-conjugate inverse of this exponential substitution matrix are $F(t)^k/k!$ for $F(t)=(e^{at}-e^{bt})/(a-b)$. To see this, the product of two exponential substitution arrays uses the substitution of one column series into the other, and the sign conjugation changes $G^{-1}(t)$ to $-G^{-1}(-t)$. For $a\ne b$ over $\mathbb Q(a,b)$, the coefficient $n![t^n]F(t)^k/k!$ is the divided difference of $u^n$ on $X_k$: the node denominators are $(a-b)^k(-1)^{k-i}i!(k-i)!$. The divided difference equals $h_{n-k}(X_k)$; apply its divided-difference recursion to $\sum_{n\ge0}u^nz^n=(1-uz)^{-1}$ to obtain $z^kH_k(z)$. Both sides are polynomial over $\mathbb Z[a,b]$, so the formula includes equal or zero parameters. For $k=0$ the single node is $0$ and the formula yields the zeroth unit column.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
