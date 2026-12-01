# Sun Conjecture 4.17(ii): exact finite-dilogarithm trace for the remaining digit

**Partial progress**

## Original problem

REMAINING after Le Lan: for primes p>3 with A_k=(13k²+15k+2)C(4k,k)/((3k+1)(3k+2)9^k): Σ_{k=0}^{(p−1)/2}A_k≡3(p/3) (mod p); Σ_{k=0}^{p−1}A_k≡(p/3)+(2/3)p²B_{p−2}(1/3) (mod p³); and for every n≥1, (Σ_{k<pn}A_k−(p/3)Σ_{k<n}A_k)/(pn)²∈Z_p.

p>3 prime; B_m(x) Bernoulli polynomial; (·/3) Legendre symbol.

[Section 4, Conjecture 4.17 (ii) and the final integrality claim](https://arxiv.org/abs/2307.03086)

## Result

Put $u_a=(c_a^p/c_a'-1)/p$ before reduction modulo $p$. The other two baseline terms are $4c_a'^{-3}(1+pu_a)^{-3}-3c_a'^{-4}(1+pu_a)^{-4}$. Their expansion is

$$
\frac{4c_a'-3}{9a'}-\frac43 p u_a
   +p^2\left(\frac83-\frac{2}{3a'}\right)u_a^2\pmod{p^3}.
$$

The two products of $1+pu_a=c_a^p/c_a'$ are identical, since the products of the $c_a$ are $3w$ and $3\bar w$ and their ratio is a root of unity. Consequently

$$
\Delta\sum_a u_a=-p\,\Delta \prod_a u_a
       \equiv \frac p2\,\Delta\sum_a u_a^2\pmod{p^2}.
$$

In the congruence, the signed difference of the squares of the two sums of $u_a$ vanishes modulo $p$, as the sums agree modulo $p$. The baseline signed trace $\Delta\sum_a(4c_a'-3)/(9a')=\delta d/9$ uses $\Delta\sum_a 1/a=d$. Adding the dilogarithm term gives

$$
S_p\equiv\delta+\frac{9p^2}{d}\Delta\sum_a
       \left[\left(2-\frac{2}{3a'}\right)u_a^2
                 -\frac{4}{3a'}L_2(c_a)\right]\pmod{p^3}.        \tag{B}
$$

The root filter at the third roots of unity gives $L_2(w)-L_2(\bar w)=dB_{p-2}(1/3)/6$, as proved in #9972 §4. This also follows directly from $h_1-h_2=3\delta h_0$ with $h_r=\sum_{1\le j<p,\ j\equiv r\bmod3}j^{-2}$ and the Bernoulli power sum $h_0=\delta B_{p-2}(1/3)/18\bmod p$. Apply inverse Frobenius in (B) and use this root filter. The resulting required identity is (A), with coefficients $1/a$, $1/(2a)-3/2$, and $-1/3$ exactly as displayed.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
