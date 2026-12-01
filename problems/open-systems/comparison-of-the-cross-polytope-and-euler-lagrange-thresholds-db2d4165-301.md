# Comparison of the cross-polytope and Euler–Lagrange thresholds

**Mathematics checked, prior coverage under review**

## Original problem

For each integer n >= 2, consider the interaction energy E_{alpha,beta}[mu] = (1/2) integral integral (|x-y|^alpha/alpha - |x-y|^beta/beta) dmu(x)dmu(y) over Borel probability measures mu on R^n, with real parameters alpha > beta >= 2. A unit simplex measure assigns mass 1/(n+1) to each vertex of a regular n-simplex of side length 1. Its transition threshold T_n(beta) separates parameters alpha > T_n(beta), where unit simplex measures uniquely minimize the energy up to translations and rotations, from beta < alpha < T_n(beta), where they do not minimize it. For real t > 0, define f_n(t) = [n - (2n/(n+1))^{t/2} - n((n-1)/(n+1))^{t/2}]/t and phi_n(t) = -[(n+1)(2n-2+2^{t/2})/(2n^2)]^{1/t}. For each real beta >= 2, define A_n(beta) = max{a >= 2 : f_n(a) = f_n(beta)} and A_n^*(beta) = max{a >= 2 : phi_n(a) = phi_n(beta)}. These are, respectively, the earlier Euler–Lagrange lower bound and the new lower bound obtained by comparing unit simplex energy with the minimum energy among measures assigning equal mass to the 2n points +/-r e_i, where r >= 0 and e_i are the standard coordinate vectors. Is A_n^*(beta) >= A_n(beta) for every integer n >= 2 and every real beta >= 2, with equality if and only if beta = 2 or A_n^*(beta) = beta?

[Conjecture 4.7](https://arxiv.org/abs/2404.02322)

## Result

For every integer $n\ge2$ and real $\beta\ge2$, $A_n^*(\beta)\ge A_n(\beta)$, with equality exactly if $\beta=2$ or $A_n^*(\beta)=\beta$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
