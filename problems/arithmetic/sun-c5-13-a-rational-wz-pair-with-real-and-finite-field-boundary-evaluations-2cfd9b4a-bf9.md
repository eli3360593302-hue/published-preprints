# Sun C5.13: a rational WZ pair with real and finite-field boundary evaluations

**Independently checked answer**

## Original problem

Prove Σ_{k≥0}C(2k,k)³4096^{−k}(9(42k+5)(H^{(4)}_{2k}−H^{(4)}_k/16)+25/(2k+1)³)=5π³/6, and for odd primes p≠5 that the truncation to (p−3)/2 is ≡−4(−1/p)B_{p−3} (mod p).

H^{(4)}_n=Σ_{j≤n}j^{−4}.

[Section 5, Conjecture 5.13 (v10 numbering; the catalogue says 5.11), eq. (5.14) and part (ii)](https://arxiv.org/abs/2307.03086)

## Result

Put $A_n=64^{-n}(\tfrac12)_n^3/(n!)^3=\binom{2n}{n}^3/4096^n$, $L_n=42n+5$, and $\mathcal H_{n,j}=\sum_{r=0}^{n-1}(r+\tfrac12)^{-j}$. Define

$$
V_n=A_n\left[\frac9{16}L_n\mathcal H_{n,4}+\frac{25}{(2n+1)^3}\right].
$$

Here $\mathcal H_{n,4}/16=H_{2n}^{(4)}-H_n^{(4)}/16$. We prove $\sum_{n\ge0}V_n=5\pi^3/6$ and $\sum_{n=0}^{(p-3)/2}V_n\equiv -4(-1)^{(p-1)/2}B_{p-3}\pmod p$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
