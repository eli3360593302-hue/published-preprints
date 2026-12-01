# Minimum enclosing ball of a ball intersection: sublinear excess hardness

**Partial progress**

## Original problem

For m given balls B(a_i,r_i)={x in R^n: ||x-a_i|| <= r_i}, i=1,...,m, whose intersection has nonempty interior, consider the problem of finding a center a in R^n and the smallest radius r>0 such that intersection_{i=1}^m B(a_i,r_i) is contained in B(a,r). Polynomial-time solvability is known when m <= n, while the problem is NP-hard in general. How large can m be, as a function of n, such that this smallest enclosing ball problem is still solvable in polynomial time?

[Section 1, Introduction](https://arxiv.org/abs/2501.15399v2)

## Result

If the input representation requires the radii themselves to be rational, take dyadic outward approximations with each squared increase bounded by $g/4$. A dyadic mesh $1/D$ with $D$ a power of two of size $O((k+d+5)/g)$ suffices, by taking the first mesh point whose square lies above the integer squared radius, using integer comparisons. With the circular constants here all integer fields of the squared representation, and all numerators and denominators of the rational representation, are bounded by a polynomial in the input dimension. This proves strong NP-hardness and also makes the gap meaningful in polynomial bit complexity.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
