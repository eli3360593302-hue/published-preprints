# Integrality of Di Yang's Legendre-transformed coefficients

[Read the full proof](../../proof-notes/2026-12-01/arithmetic/integrality-of-di-yang-s-legendre-transformed-coefficients-571dbe54-b51.md)

**Independently checked answer**

## Original problem

Let D=r d/dr, and let m(r)∈Q[[r]] be the formal power series with m(r)=r/24+O(r²) satisfying 9(3+2Dm+6D²m)D³m−3(4Dm+3D²m)D²m−3(1+Dm)Dm=r(8D³m−2Dm+1). For each integer k≥1, define M_k by m(r)=∑_{k≥1}4^{k−1}M_k r^k/(3k+1)!. Integrality of these coefficients away from 2 is known. Is M_k an integer for every k≥1?

The recursion determines M_k uniquely (the coefficient of a_K at order r^K is 27K^3-3K != 0). First values 1,1,8,177,6234,-67965 (source). Companion kappa=2 series C_k: full integrality proved by Z. Huang (per source).

[Appendix A, Example 4 (M=QH(P^2), kappa=3), eqs. (242)-(244): 'We expect that M_k are all integers. This integrality away from 2 has been proved by Zhengfei Huang.'](https://arxiv.org/abs/2311.04200v3)

## Result

Every coefficient $M_k$ in the normalization $m(r)=\sum_{k\ge 1}4^{k-1}M_k r^k/(3k+1)!$ of the formal solution in Example 4 is an integer. In addition, $M_k$ is even for every odd $k>1$. The differential equation in the question fixes the normalization of $m$ and the coefficients.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
