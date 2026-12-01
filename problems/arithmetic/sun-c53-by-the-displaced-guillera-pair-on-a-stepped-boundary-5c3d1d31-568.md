# Sun C53 by the displaced Guillera pair on a stepped boundary

**Independently checked answer**

## Original problem

Let W(k)=binom(2k,k)^5/(-2^20)^k, P(k)=820k²+180k+13, T(k)=W(k)[P(k)(H_{2k}−H_k)+164k+18]. Then sum k=0..infinity equals 256log(2)/pi². For each odd prime p the half cutoff m=(p−1)/2 gives sum k=0..m ≡18p+26p²q_p(2)−13p³q_p(2)² modulo p⁴.

All odd primes include p=3. Original includes k=0 and k=m.

[Conjecture 53 (148)–(149)](https://arxiv.org/html/2210.07238v9#S4)

## Result

Write (C(x)=Gamma(h+x)^4/[pi^2Gamma(1+x)^4]). For j≥0,
[

rac{B(n,j+x)}{C(x)}=(-1/4)^n
rac{(h)_n^5}{n!}

rac{(h+x)_{n+j}^4}{(1+x)_{2n+j}^4}.
	ag{2}
]
At t=0, (g(n,0)=P(n)) and (partial_tg(n,0)=4(164n+18)), by the constant and first-degree terms of the polynomial. The log derivative of (2) at j=0, x=0 is (4(H_{2n}-H_n)), and its value there is (w_n). Therefore for (S_M(x)=sum_{n=0}^M G(n,x)/C(x)),
[
 S_M'(0)/4=sum_{n=0}^M w_n{P(n)(H_{2n}-H_n)+164n+18}.
	ag{3}
]

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
