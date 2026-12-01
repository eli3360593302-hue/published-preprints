# Sun C5.17: the mod-p-fourth Chu boundary and the real parameter period

**Independently checked answer**

## Original problem

With H_n^(2)=sum_{j=1}^n 1/j², H_0^(2)=0, prove the real identity for k=1 to infinity: sum [64^k/(k³ binom(2k,k)^2 binom(3k,k))] ((55k−15)H_{k−1}^(2)+8/k)=8π⁴/3. Also for every odd prime p prove sum for k=1..p−1 of [binom(2k,k)^2 binom(3k,k)/64^k] ((55k+15)H_k^(2)−8/k) ≡ −48q+24p q²−16p²q³+12p³q^4 mod p^4, q=(2^(p−1)−1)/p.

All positive k in the real branch; all odd primes including 3 and 5 in the modular branch; congruence of p-integral rationals.

[Section 5, Conjecture 5.17, equation (5.16) and the following congruence. Remark 5.18 is independent.](https://arxiv.org/pdf/2307.03086v10#page=27)

## Result

Put

$$
b_n=\frac{64^n}{n^3\binom{2n}{n}^2\binom{3n}{n}},\quad
 A_n(t)=t^2 b_n Z_{n-1}(t),\quad V_n(t)=11n-3-\frac{8t^2}{n}.
$$

We prove the entire function $Y(t)=\sum_{n\ge1} A_n(t)V_n(t)$ equals $8\sin^2(\pi t)$. The two ratios, initially away from zeros, are

$$
\frac{A_{n+1}(t)}{A_n(t)}
  =\frac{32(n^2-t^2)(n^2-4t^2)}{3n(3n+1)(3n+2)(2n+1)},\quad
 \frac{A_n(t+1)}{A_n(t)}
  =-\frac{(n+t)(n+2t)(n+2t+1)}
         {(n-t-1)(n-2t-1)(n-2t-2)}.
$$

The first follows by dividing adjacent terms. The second telescopes the four finite factors $(1\pm t)_{n-1},(1\pm2t)_{n-1}$ and the external $t^2$. The formula holds for $n=1$ by cancellation. Define

$$
U(n,t)=\frac{3(n-1)(3n-2)(3n-1)(2n-1)}
               {(n-t-1)(n-2t-1)(n-2t-2)} .
$$

The exact certificate is

$$
A_n(t+1)V_n(t+1)-A_n(t)V_n(t)
  =A_{n+1}(t)U(n+1,t)-A_n(t)U(n,t).
$$

For a polynomial check after dividing by $A_n(t)$, multiply by $n(n-t-1)(n-2t-1)(n-2t-2)$ and insert the displayed ratios. Both sides become

$$
-n\bigl(22n^4-39n^3+(160t^2+160t+56)n^2
       -(192t^2+192t+45)n-128t^4-256t^3-128t^2+6\bigr).
$$

For fixed generic $t$, the $n=1$ certificate vanishes by its $n-1$ factor; the other end vanishes since $b_{n+1}/b_n\to16/27$, $Z_{n-1}$ is bounded and $U(n,t)=O(n)$. Hence $Y(t+1)=Y(t)$ off the discrete exceptional parameters, and then everywhere by analyticity.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
