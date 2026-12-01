# The concave envelope gives the exact monomial convexification error

**Independently checked answer**

## Original problem

For every integer n >= 2 and every real r > 1, let f:[1,r]^n -> R be the multilinear monomial f(x)=prod_{j=1}^n x_j, let G={ (x,w) in [1,r]^n x R : w=f(x) }, and define its convex-hull error by mu(conv G)=max_{(x,w) in conv G}|w-f(x)|. Define D_{r,n}=max_{i=1,...,n-1}{(1+i(r-1)/n)^n-r^i} and E_{r,n}=1+((r^n-1)/(r-1))[(n-1)/n*((r^n-1)/(n(r-1)))^(1/(n-1))-1]. Prove that D_{r,n} <= E_{r,n}; equivalently, prove that mu(conv G)=E_{r,n}, given that the convex- and concave-envelope errors are D_{r,n} and E_{r,n}, respectively.

[Section 4.1.2, Comparing D_{r,n} and E_{r,n}](https://arxiv.org/abs/1704.00424v3)

## Result

For every r>1 and integer n≥2, D_{r,n}≤E_{r,n}, with equality exactly for n=2. Consequently the full convex hull error equals E_{r,n}. The proof compares the errors at each of the exact convex-envelope breakpoints, for all r>1 at once.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
