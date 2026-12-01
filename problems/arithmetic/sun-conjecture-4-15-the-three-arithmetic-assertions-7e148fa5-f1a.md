# Sun Conjecture 4.15 — the three arithmetic assertions

**Independently checked answer**

## Original problem

Let H_m=\sum_{j=1}^m 1/j (H_0=0), let B_m(x) be the mth Bernoulli polynomial, and let K=\sum_{j=0}^{\infty}((3j+1)^{-2}-(3j+2)^{-2}). For each prime p>3, write \chi_p=(p/3) for the Legendre symbol and let \mathbb Z_p be the ring of p-adic integers. Set A_k=(95k^2+84k+16)\binom{4k}{k}/((3k+1)(3k+2)(9/8)^k). The known identity \sum_{k=1}^{\infty}(95k^2-84k+16)(9/8)^{k-1}/[k(3k-1)(3k-2)\binom{4k}{k}]=2\pi/\sqrt3 motivates the following question: Can one prove, for every prime p>3, that \sum_{k=0}^{(p-1)/2}A_k\equiv6\chi_p\pmod p and \sum_{k=0}^{p-1}A_k\equiv8\chi_p-(20/3)p^2B_{p-2}(1/3)\pmod{p^3}; for every such p and every positive integer n, that [\sum_{k=0}^{pn-1}A_k-\chi_p\sum_{k=0}^{n-1}A_k]/(pn)^2\in\mathbb Z_p; and that \sum_{k=1}^{\infty}\frac{(95k^2-84k+16)(H_{4k-1}-H_{k-1})-25k+12^{k-1}}{k(3k-1)(3k-2)\binom{4k}{k}}=\pi\log3/\sqrt3+15K/4?

K=Σ_j((3j+1)^{−2}−(3j+2)^{−2}).

[Section 4, Conjecture 4.15](https://arxiv.org/abs/2307.03086v10)

## Result

Put $Q=9/8$ and

$$
S_N=\sum_{k=0}^{N-1}\frac{(95k^2+84k+16)\binom{4k}{k}}{(3k+1)(3k+2)Q^k}.
$$

We prove for every prime $p>3$, with $\delta=(p/3)$,

$$
S_{(p+1)/2}\equiv6\delta\pmod p,\qquad
 S_p\equiv8\delta-\frac{20}{3}p^2 B_{p-2}(1/3)\pmod{p^3},
 \qquad
 \frac{S_{pn}-\delta S_n}{(pn)^2}\in\mathbb Z_p\quad(n\ge1).
$$

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
