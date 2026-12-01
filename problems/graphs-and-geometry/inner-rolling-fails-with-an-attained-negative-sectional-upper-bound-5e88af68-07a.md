# Inner rolling fails with an attained negative sectional upper bound

**Independently checked answer**

## Original problem

If sec(M)≤c and a smooth convex λ-concave domain satisfies the stated injectivity and, for c<0, horoconvexity conditions, does the curvature-c model radius R_λ ball roll internally at each boundary point?

Complete smooth simply connected dimension≥2, domain compactly inside a ball of radius inj(M)/2, λ>0 and c<0 implies λ>√(−c) and every inward principal curvature≥√(−c). Inward principal curvatures≤λ. R_λ from ct_c(R)=λ.

[Kostiantyn Drach §6 Question 3, final refined conjecture; sphere constraints eq.(2.1)](https://link.springer.com/article/10.1007/s12220-026-02436-7)

## Result

The construction can be tuned for every $c=-a^2<0$ and $\lambda>a$. Choose $K\in(a,\lambda)$ close enough to $\lambda$ and $k_0>a$ close enough to $a$ so that $K^{-1}\operatorname{artanh}(k_0/K)<a^{-1}\operatorname{artanh}(a/\lambda)$. Such a choice exists by continuity, since at $K=\lambda,k_0=a$ the first side is $a/\lambda$ times the second. Use physical curvature $-K^2$ inside a sufficiently large central patch and $-a^2$ outside, choose end disks large enough that their capped curvatures are below $\lambda$, move them far apart so that the half-width before enlargement is arbitrarily small, then expand by $K^{-1}\operatorname{artanh}(k_0/K)$ and smooth with strict margins as above. No new case is needed for the counterexample to the stated universal conjecture.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
