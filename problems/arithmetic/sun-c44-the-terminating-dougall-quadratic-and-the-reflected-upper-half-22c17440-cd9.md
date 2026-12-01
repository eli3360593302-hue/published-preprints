# Sun C44: the terminating Dougall quadratic and the reflected upper half

**Independently checked answer**

## Original problem

Let W_k=(4k+1) binom(2k,k)^4/256^k. For all primes p>3 both half and full cutoffs of W_k*(H^(2)_(2k)−H^(2)_k/2) are 7 p² B_(p−3)/6 mod p³. For all odd primes (including 3), both half and full cutoffs of W_k H^(3)_(2k) are 3 p B_(p−3)/2 mod p².

Exactly the two prime ranges and moduli; two cutoffs (p−1)/2 and p−1 each, lower endpoint 0. Standard Bernoulli B0=1.

[Sun C44 (125)–(126), rendered lines 1058–1071.](https://arxiv.org/html/2210.07238v9#S3)

## Result

In [Sun arXiv:2210.07238v9 C44 (125)–(126)](https://arxiv.org/html/2210.07238v9#S3), put

$$
m=(p-1)/2,\qquad W_k=(4k+1)\binom{2k}{k}^4/256^k .
$$

Let $S_2=\sum_{k=0}^m W_k(H_{2k}^{(2)}-\tfrac12H_k^{(2)})$, $S_3=\sum_{k=0}^m W_k H_{2k}^{(3)}$. We prove
$S_2\equiv \tfrac76p^2B_{p-3}\pmod{p^3}$ for $p>3$ and
$S_3\equiv \tfrac32pB_{p-3}\pmod{p^2}$ for odd $p$. Then we pass to the full truncations. Guo–Lian [(1.7), JDEA 27, 453–461](https://doi.org/10.1080/10236198.2021.1906236), cited in Sun's Remark 44, proves the half $S_2\equiv0\pmod{p^2}$, one order lower. [Wang–Hu, arXiv:2010.13638, Theorem 1.2 (1.7)](https://arxiv.org/pdf/2010.13638#page=3) gives the exact unweighted fifth-order input below; it has no harmonic weight. No same-scope weighted result emerged from the checked papers, preprints and GitHub/Lean searches.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
