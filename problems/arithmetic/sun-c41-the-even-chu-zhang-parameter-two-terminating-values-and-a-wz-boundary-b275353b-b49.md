# Sun C41: the even Chu–Zhang parameter, two terminating values, and a WZ boundary

**Independently checked answer**

## Original problem

B_k=(4k)!/((k!)^4*(-1024)^k). Second harmonic weight V_k=(20k+3)(H2_(4k)-H2_(2k)/4-H2_k/16)+1/(4k+1), all H2 are order two. Real sum k>=0 B_k V_k is pi/6. For each prime p>3, p times full sum k=0..p-1 B_k V_k is (-1/p)+(10/3)p^2 E_(p-3) modulo p^3.

Every prime p>3, full p−1 cutoff and prefactor p. Includes exceptional k with p dividing 4k+1; uses secant Euler convention E2=-1.

[C41 (119)–(120), rendered lines 1025–1033. Full same-scope alternate publication https://arxiv.org/pdf/2307.03086v6#page=53 Conjecture 6.19.](https://arxiv.org/html/2210.07238v9#S3)

## Result

Use the [Chu–Zhang acceleration, as transcribed in Hou–He–Wang (3.1)](https://arxiv.org/html/2305.00498v4#S3). For the five variables $a,b,c,d,e$ put $P=1+a-b$, $Q=1+2a-b-c-d-e$. Its right side is Dougall's well-poised sum

$$
\sum_{n\ge0}\frac{(a+2n)(b,c,d,e)_n}{(1+a-b,1+a-c,1+a-d,1+a-e)_n}.
$$

On the left, after multiplication by $Q$, the $n$-th term is

$$
\frac{(-1)^n(c,d,e,P-c,P-d,P-e)_n}
{(1+a-c,1+a-d,1+a-e,1+Q)_n(P)_{2n}}
\left[(Q+e+2n)(a-e+n)+\frac{(e+n)(P-c+n)(P-d+n)}{P+2n}\right].
$$

This uses $Q/(Q)_{n+1}=1/(1+Q)_n$. Set $a=b=1/2+x,\ c=1/2,\ d=1/4+x,\ e=3/4+x$, so $P=1,\ Q=-x$. The bracket becomes $(20n+3)(4n+1)/32-x^2/2$; the $x$-independent carrier is $B_n/(4n+1)$. Indeed $(1)_{2n}=4^n n!(1/2)_n$ and $(1/4)_n/(5/4)_n=1/(4n+1)$. Write

$$
R_n(x)=\prod_{j=0}^{n-1}
\frac{(1-x^2/(j+1/4)^2)(1-x^2/(j+3/4)^2)}{1-x^2/(j+1)^2}.
$$

Multiplying through by 32 and applying Dougall's gamma value to the right gives

$$
\sum_{n\ge0}B_n R_n(x)\left(20n+3-\frac{16x^2}{4n+1}\right)
=8\frac{\Gamma(1+x)\Gamma(1-x)}{\Gamma(1/2+x)\Gamma(1/2-x)}
=8x\cot(\pi x).                                             \tag{A}
$$

Here Dougall's denominator factors other than $\Gamma(1/2\pm x)$ are $\Gamma(3/4),\Gamma(1/4)$, and the remaining numerator factors $\Gamma(5/4),\Gamma(3/4)$ give $1/4$. The formula initially holds for real $x<0$ near zero by $Q>0$; the left converges normally near zero since the term ratios tend uniformly to $-1/4$ away from parameter poles. Formula (A) is therefore an identity near zero. The sum of the order-two reciprocals of the two quarter progressions is $16H_{4n}^{(2)}-4H_{2n}^{(2)}$, so the coefficient of $x^2$ on the left is $-16\sum B_n V_n$. On the right it is $-8\pi/3$. This proves (119).

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
