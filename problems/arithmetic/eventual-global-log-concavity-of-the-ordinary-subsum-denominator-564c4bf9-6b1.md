# Eventual global log-concavity of the ordinary subsum denominator

**Partial progress**

## Original problem

For n≥1 let D_n(x)=Π_{i=1}^n (1+x^i)^{⌊log_2(n/i)⌋+1} = Σ_{k=0}^{d_n} a_{n,k}x^k (known palindromic and unimodal). Conjecture 4 of the source: the coefficient sequence of D_n is log-concave (a_{n,k}^2 ≥ a_{n,k−1}a_{n,k+1} for 1≤k≤d_n−1) for every n∉{3,5,6,7}.

Earlier seat: true for all n≤160 (unaudited exact computation).

[Section 3, Ordinary partitions](https://arxiv.org/abs/2605.10512)

## Result

**Theorem 1.** There exists $N_*$ such that $a_{n,k}^2>a_{n,k-1}a_{n,k+1}$ for every $n\ge N_*$ and every internal $k$ of $D_n$.

The ordinary subsum denominator $D_n$ has strictly log-concave coefficients at every internal index for all sufficiently large integers $n$. The original weak inequalities hold for $1\le n\le512$ with exactly the four printed exceptions $3,5,6,7$. For every $n\ge512$, the first and last 200 internal indices satisfy the strict inequalities by an exact Newton certificate.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
