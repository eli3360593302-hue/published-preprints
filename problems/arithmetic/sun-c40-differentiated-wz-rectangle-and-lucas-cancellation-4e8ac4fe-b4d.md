# Sun C40: differentiated WZ rectangle and Lucas cancellation

**Independently checked answer**

## Original problem

B_k=binom(2k,k)^2 binom(4k,2k)/(-1024)^k and V_k=(20k+3)(H_(2k)-3H_k)+12. Real sum k>=0 of B_k V_k is 56 log(2)/pi. For every odd prime p, sum k=0..p-1 B_k V_k is (−1/p)(12+21p q_p(2)) modulo p².

All odd primes including p=3; full k=p−1 included; all rational cancellations in the original followed by mod p².

[Sun C40 (117)–(118) v9, rendered lines 1011–1019.](https://arxiv.org/html/2210.07238v9#S3)

## Result

The binomial expansion of $2^p$ gives $2q\equiv \sum_{j=1}^{p-1}(-1)^{j-1}/j=-H_m\pmod p$. Put $A=(1/2)_m$. Then

$$
A/m!=4^{-m}\binom{p-1}m
\equiv\chi(1+pq)\pmod{p^2},
$$

using $4^m=2^{p-1}=1+pq$ and $\binom{p-1}m\equiv\chi(1-pH_m)\pmod{p^2}$.
For $n<m$, the reciprocal of $(1+3x)_{n-m}$ has derivative $3(-1)^{m-n-1}(m-n-1)!$ and value zero. Thus the $n=0$ summand is

$$
F'_{0,m}(0)=-3(4-p)(m-1)!/A
\equiv\chi[24+p(18-24q)]\pmod{p^2}.
$$

At $n=m$, the ratio $(1/2)_{3m}/A=(p/2)_{2m}$ shows that $U_{m,m}(0)/p\equiv-\chi/2\pmod p$, by $16^m\equiv1$, $(p-2)!\equiv1$, and $(m!)^2\equiv-\chi\pmod p$ (Wilson). Hence $F_{m,m}(0)\equiv3\chi p\pmod{p^2}$. The logarithmic derivative of $U_{m,m}$ is $5\sum_{j=0}^{m-1}(1/2+j)^{-1}-2H_m=10H_{p-1}-7H_m\equiv14q\pmod p$, giving

$$
F'_{m,m}(0)\equiv\chi p(-12+42q)\pmod{p^2}.
$$

For $1\le n<m$, divide the fixed rising factor $(1/2)_{m+2n}$ by $p$ and reduce it to $A(2n-1)!/2$. Also $(m-n-1)!/A\equiv \chi(-1)^{n+1}/(1/2)_{n+1}\pmod p$. Inserting those factors and the reciprocal derivative gives

$$
F'_{n,m}(0)/p\equiv
\chi \binom mn 4^{-n}\left(\frac6n+\frac{18}{2n+1}\right)\pmod p,
$$

where $(20n+4)/(n(2n+1))=4/n+12/(2n+1)$ and $(-1)^n\binom{2n}n/16^n\equiv 4^{-n}\binom mn$.
Write $P(u)=\sum_{j=1}^m \binom mj u^j/j$. Using $2n+1\equiv-2(m-n)$ and $4^m\equiv1$, the interior sum divided by $\chi p$ is

$$
6P(1/4)-9P(4)+3/m\pmod p.
$$

For $L(y)=\sum_{j=1}^{p-1}y^j/j$, differentiation or the binomial theorem gives

$$
P(y^2-1)=L(y)+L(-y)-H_m,\qquad
L(y)+L(-y)\equiv \frac{2-(1-y)^p-(1+y)^p}{p}\pmod p.
$$

These are polynomial formulas, with the quotient on the right integral coefficientwise at $p$. Put $s^2=5$ and $\phi=(1+s)/2$, $\bar\phi=(1-s)/2$. Their product is $-1$. The integer $J_p=\phi^p+\bar\phi^p=1+p\lambda$ for some integer $\lambda$, by the quadratic recurrence and Frobenius, or by the binomial theorem with $\phi+\bar\phi=1$. At $y=s/2$ the two powers in the last quotient sum to $2^{-p}(J_p^3+3J_p)$, since $2\pm s=\phi^3,\bar\phi^3$. At $y=s$ their sum is $2^p J_p$. Thus the two finite logarithm values are $2q-3\lambda$ and $-2q-2\lambda$ modulo $p$, respectively. The $\lambda$ terms cancel in $6P(1/4)-9P(4)$, and $3H_m+3/m\equiv-6q-6$. The interior contribution is $\chi p(24q-6)\pmod{p^2}$. This uses no division by $s$, so it includes $p=5$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
