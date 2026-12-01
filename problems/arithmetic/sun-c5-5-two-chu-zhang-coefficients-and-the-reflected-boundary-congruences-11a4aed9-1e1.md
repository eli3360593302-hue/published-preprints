# Sun C5.5: two Chu–Zhang coefficients and the reflected boundary congruences

[Read the full proof](../../proof-notes/2026-12-01/arithmetic/sun-c5-5-two-chu-zhang-coefficients-and-the-reflected-boundary-congruences-11a4aed9-1e1.md)

**Independently checked answer**

## Original problem

Let H_n^(m)=sum_{j=1}^n 1/j^m for n≥0 and m=2,3, with H_0^(m)=0. Let B_n be the Bernoulli numbers defined by t/(e^t−1)=sum_{n=0}^∞ B_n t^n/n!. Can one prove both series identities
sum_{k=1}^∞ [(-16)^k ((5k−1)H_{k−1}^(2)−4(4k−1)/(2k−1)^2)]/[(2k−1)k² binom(2k,k) binom(4k,2k)] = π⁴/6,
sum_{k=1}^∞ [(-16)^k ((5k−1)H_{k−1}^(3)+12(4k−1)/(2k−1)^3)]/[(2k−1)k² binom(2k,k) binom(4k,2k)] = −4π²ζ(3),
and, for every odd prime p, both congruences
sum_{k=0}^{(p−3)/2} [binom(2k,k) binom(4k,2k)/((2k+1)(−16)^k)] ((5k+1)H_k^(2)+4(4k+1)/(2k+1)^2) ≡ −(p/6)B_{p−3} (mod p²),
sum_{k=0}^{(p−3)/2} [binom(2k,k) binom(4k,2k)/((2k+1)(−16)^k)] ((5k+1)H_k^(3)−12(4k+1)/(2k+1)^3) ≡ −6B_{p−3} (mod p)?

H_n^{(m)} generalized harmonic numbers, H_0=0; congruences in the p-adic rationals.

[Section 5, Conjecture 5.5](https://arxiv.org/abs/2307.03086)

## Result

For the odd terms in (H), $D_l=-2\sum_{i>v_l,\ i\text{ even}}i^{-1}$ and $H_l^{(2)}=-4\sum_{i>v_l,\ i\text{ even}}i^{-2}$. Denote increasing-index harmonic sums over prescribed parities by $M(\text{parities};\text{exponents})$ with $O,E$ for odd, even. Collecting the odd terms and the endpoint constants just evaluated gives

$$
[t]L=-64 M(OEE;111)-48M(OE;12)-16M(OE;21)-4M(O;3)-\tfrac34J.
$$

The respective $M$'s are $-3b/16,\ 7b/16,\ -7b/16,\ b/4$. To check, insert $(1\pm(-1)^j)/2$ at each index and use [Tauraso, Corollaries 2.4–2.5 and Theorem 2.1](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v17i1r16/pdf#page=6). In signed-index notation, the depth-two odd-even sum is $\tfrac14(H(1,2)+H(1,-2)-H(-1,2)-H(-1,-2))=7b/16$; reversing both indices gives the other. In the depth-three case, the unsigned $H(1,1,1)=0$, the outer single-sign terms cancel, and $8M(OEE;111)=H(1,-1,1)-2H(-1,-1,1)-H(-1,-1,-1)$. The three Fermat-quotient terms cancel, leaving $-3b/2$. The singleton odd cube follows by reflection of the even cube. This proves $[t]L=-3b/2$ and (F) equals $5pb/2$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
