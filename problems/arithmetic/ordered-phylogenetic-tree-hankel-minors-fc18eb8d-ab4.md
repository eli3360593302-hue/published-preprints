# Ordered phylogenetic tree Hankel minors

**Partial progress**

## Original problem

For every finite strictly increasing row and column index tuple of the same length with indices >=0, the minor of H=(d_(i+j)(x)) has nonnegative polynomial coefficients, where d_n(x)=sum_{k=0}^n D(n,k)x^k, D(0,0)=1, D(n,0)=0 for n>=1, and D(n,k)=(n+k)!/k! binom(n-1,k-1) for 1<=k<=n.

Formula (4.39) counts rooted trees with n+1 labelled leaves, linearly ordered children, and k internal vertices. The original indeterminate is x, marking internal vertices. Nonnegative numerical evaluations alone do not imply coefficientwise positivity.

[https://arxiv.org/html/2507.18959v1#Thmconjecture4.17](https://arxiv.org/html/2507.18959v1#Thmconjecture4.17)

## Result

For any $i<i'$, $j<j'$, set $A=(i+j+1)!(i'+j'+1)!$ and $B=(i+j'+1)!(i'+j+1)!$. The ratios of successive terms of $(n+1)!$ strictly increase, hence $A\ge B$. The original two-by-two determinant equals

$$
A \big(u_{i+j}u_{i'+j'}-u_{i+j'}u_{i'+j}\big)
 +(A-B)u_{i+j'}u_{i'+j}.
 \tag{2}
$$

Every coefficient is nonnegative. The one-by-one case is immediate. This calculation pays the factorial normalization for order two. General coefficientwise preservation cannot be inferred from the numerical Hadamard product theorem; Sokal recorded a specific counterexample for the $n!$ multiplier, [Monatsh. Math., end of §6.1](https://doi.org/10.1007/s00605-022-01687-0).

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
