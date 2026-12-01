# Sun Conjecture 31: the two shifted derivatives at base 256

**Independently checked answer**

## Original problem

Write W_k=binom(2k,k)^3/256^k, L=sqrt(3)/(2sqrt(pi))*Gamma(5/6)^3. Then (92) sum_{k>=0} (6k+1)W_k H_k = (4/3)L - 8 log2/pi, (93) same weighting H_(2k) = (2/3)L-8 log2/(3pi); (94) for every odd prime p, h=(p-1)/2, sum_{k=0}^h W_k[(6k+1)(3H_(2k)-H_k)-1] ≡ (-1)^((p+1)/2) mod p^4; (95) for every prime p>3, sum_{k=0}^h W_k[(6k+1)(H_(2k)-H_k)+1] ≡ (-1/p)[1+(4/3)p q_p(2)-(2/3)p^2 q_p(2)^2] mod p^3.

H_0=0, p odd for (94), p>3 for (95); arithmetic starts at 0 and ends at (p-1)/2; q_p(2)=(2^(p-1)-1)/p.

[arXiv:2210.07238v9 p.22, C31 (92)–(95) dated 2022-12-04.](https://arxiv.org/pdf/2210.07238v9#page=22)

## Result

Put $V(v)=S(0,v)$. The accelerated identity [Hou–He–Wang (3.3)](https://arxiv.org/html/2305.00498v4#S3), with their $c=1/2+v$ and after multiplication by four, states

$$
\sum_{n\ge0}\frac{6n+1-2v}{4^n}
     \frac{(1/2)_n(1/2+v)_n(1/2-v)_n}{(n!)^2(1-v)_n}
  =\frac{4\Gamma(1-v)}{\sqrt\pi\Gamma(1/2-v)}.                       \tag{8}
$$

The identity admits meromorphic continuation in $v$: the left converges locally uniformly away from the poles by its geometric factor. In particular at $v=j+1/2$ and $v=-j-1/2$, $0\le j\le h$, the sum terminates by $n=j$ and has value $0$ and $4(1/2)_{j+1}/j!$, respectively. Consequently

$$
\mathcal R(v)=\frac{(1-v)_h V(v)}{(1/2-v)_{h+1}}
$$

is a polynomial of degree at most $h$. Indeed the numerator has degree at most $2h+1$ and its $h+1$ distinct positive half-integer roots pay the full denominator. At $v=-j-1/2$ it takes the value $4(1/2)_{h+1+j}/(h+1+j)!$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
