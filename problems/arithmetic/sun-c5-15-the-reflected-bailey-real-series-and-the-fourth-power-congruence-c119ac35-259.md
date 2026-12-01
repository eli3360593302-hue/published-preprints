# Sun C5.15: the reflected Bailey real series and the fourth-power congruence

**Independently checked answer**

## Original problem

Let H_n^(2)=sum_{j=1}^n 1/j^2 for every integer n>=0, with H_0^(2)=0. Prove that sum_{k=1}^infinity 8^k/(k^3 binom(2k,k)^2 binom(3k,k))H_{k-1}^(2)+4/k)=pi^4/24 and that, for every odd prime p, sum_{k=1}^{p-1} binom(2k,k)^2 binom(3k,k)/8^kH_k^(2)-4/k) is congruent modulo p^4 to -12q_p(2)+6p q_p(2)^2-4p^2 q_p(2)^3+3p^3 q_p(2)^4, where q_p(2)=(2^(p-1)-1)/p.

H_n^{(m)}=Σ_{j≤n}j^{−m}, H_0=0.

[Section 5, Conjecture 5.15](https://arxiv.org/abs/2307.03086)

## Result

Set $s=2t$, $d_k(s)=2^{-k}k!/(1-s)_k$, and

$$
E_M(s)=\sum_{k=0}^{M-1}e_k(s),\qquad e_k(s)=\frac{d_k(s)}{k+1-s}.
$$

Thus by (D)–(E) the desired coefficient of the $G$-sum is $4[s^0]E_M(s)$. For all shifts of the variable by integers the following rational identity holds:

$$
E_M(s+1)+E_M(s)=-\frac2s(1-d_M(s)).
$$

In fact $e_k(s+1)=-(k+1-s)e_k(s)/s$, and
$(k+1-2s)e_k(s)=2(d_k(s)-d_{k+1}(s))$ by the defining recurrence of $d_k$. After reduction $d_M(s+j)=0$ at every integer shift $j$, because $M!$ is divisible by $p^4$ and all linear denominator factors are Laurent units. Iterate the reduced translation with alternating signs $N=p^4$ times. The integer $N$ is odd and $s+N=s$ in the ring, so

$$
E_M(s)=-\sum_{j=0}^{N-1}\frac{(-1)^j}{s+j}.
$$

If $p\mid j$ the inverse of $s+j$ has only negative Laurent powers, so contributes no constant term. The other $j$'s contribute $(-1)^{j-1}/j$. Pairing the full unit sum with $N-j$ shows that the full sum of $1/j$ is zero modulo $N$; the even terms are one half of the truncated unit sum. Consequently

$$
[s^0]E_M(s)\equiv -J,\qquad
 J=\sum_{\substack{1\le j\le(N-1)/2\\p\nmid j}}\frac1j
                    \pmod {p^4}.                            \tag{F}
$$

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
