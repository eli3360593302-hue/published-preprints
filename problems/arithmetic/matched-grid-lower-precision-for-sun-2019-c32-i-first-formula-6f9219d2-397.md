# Matched-grid lower precision for Sun 2019 C32(i), first formula

**Partial progress**

## Original problem

For every prime p !=2,5 and every positive integer n, [sum k=0..pn-1 P(k)binomial(2k,k)^7/256^k - p^3 sum k=0..n-1 P(k)binomial(2k,k)^7/256^k] / [(pn)^8 binomial(2n,n)^7] belongs to Z_p, P(k)=21k^3+22k^2+8k+1.

All positive n including even,n divisible by p, arbitrary central-binomial carries. Every p !=2,5 including p3.

[Open Conjectures on Congruences (2019), Conj 32(i), pp.27-28, first number](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences)

## Result

For all odd primes $p$ and $n\ge1$, set $e=1+v_p(n)$, $c=v_p\binom{2n}{n}$. If $T(n)=\sum_{k=0}^{n-1}(21k^3+22k^2+8k+1)\binom{2k}{k}^7/256^k$, this packet proves

$$
v_p\bigl(T(pn)-p^3T(n)\bigr)\ \ge\ 4e+4c+1.
$$

The original claim for $p\ne2,5$ requires $8e+7c$. Its $n=1$ branch is independently proved in [](SUN_A42_GUILLERA_FULL_MOD_P8_AUTHOR_PROOF.md); this is additional all-$n$ precision at generally lower exponent.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
