# WNT 024:06. Prime support of an interval with square-root radius

**Independently checked answer**

## Original problem

For every positive integer k with c>0 the unique integer satisfying c^2<k≤(c+1)^2, is omega(product over i=-c,...,c of (k+i))≤2c+1? The expression is defined for k≥2; formal extension c=0 at k=1 is true.

Exact closed integer interval centered at k. The printed strict lower-square endpoint puts k=d^2 in band c=d−1. Counts distinct primes, with no multiplicity.

[https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=2](https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=2)

## Result

Write $L=2c+1$, $M=k+c$, and $M_c=c^2+3c+1$. Then $L\le M\le M_c$ and the product in the question is $L!\binom{M}{L}$. Write $p_i$ for the $i$-th prime, $\pi$ for the prime-counting function, and

$$
D_L=\prod_{\pi(L)<i\le L+1}p_i.
$$

If the product contains $L+1$ or more distinct primes, at least $L+1-\pi(L)$ of them exceed $L$. Every one of those primes divides $\binom{M}{L}$ because none divides $L!$. They are pairwise coprime, and the product of the smallest possible $L+1-\pi(L)$ primes exceeding $L$ is $D_L$. Consequently $D_L\le\binom{M}{L}\le\binom{M_c}{L}$. Thus the following exact comparison certifies the entire $c$-band:

$$
D_L>\binom{M_c}{L}. \tag{1}
$$

The mechanism is the primorial comparison from [Erdős and Selfridge, *Some Problems on the Prime Factors of Consecutive Integers II*, Theorem 1 and its proof, pp. 490–491](https://www.math.u-bordeaux.fr/~pchretie/seminaire/notes/ErdosSelfridge.pdf), which gives an eventual bound via $f_0(n)=O(\sqrt{n/\log n})$. We need a threshold with no hidden constant and the original finite range below it.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
