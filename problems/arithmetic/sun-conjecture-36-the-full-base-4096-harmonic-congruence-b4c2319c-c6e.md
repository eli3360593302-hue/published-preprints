# Sun Conjecture 36: the full base-4096 harmonic congruence

**Independently checked answer**

## Original problem

For each prime p>3, h=(p-1)/2, sum_{k=0}^h binom(2k,k)^3 * ((42k+5)(H_(2k)-H_k)+7)/4096^k ≡ (-1/p)[7+10p q_p(2)-5p² q_p(2)²] mod p³, q_p(2)=(2^(p-1)-1)/p.

Original primes p>3 (including 5 and 7), k=0..(p-1)/2, harmonic H_0=0, modulus p^3.

[arXiv:2210.07238v9 p.24 C36 (106), dated 2022-12-09.](https://arxiv.org/pdf/2210.07238v9#page=24)

## Result

The diagonal is $H_s(n)=F_s(n+1,n)+G_s(n,n)$, with the second argument of $F_s(n+1,n)$ as in Guillera. (Hou–He–Wang arXiv:2305.00498v4 §4 prints an extra $+1$ there.) Its form is

$$
H_s(n)=B_s(n,n)\left(22n+3+2s-
                     \frac{(2n+1)(n+1/2-s)}{2n+1+s}\right).
$$

In particular $B_0(n,n)=\binom{2n}{n}^3/4096^n$ and its logarithmic derivative in $s$ at zero is $H_{2n}-H_n$. The constant and linear coefficients of the bracket in $s$ are $(42n+5)/2$ and $7/2$. Hence the full original left side is $2T'(0)$ with $T(s)=\sum_{n=0}^{h}H_s(n)$ and $h=(p-1)/2$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
