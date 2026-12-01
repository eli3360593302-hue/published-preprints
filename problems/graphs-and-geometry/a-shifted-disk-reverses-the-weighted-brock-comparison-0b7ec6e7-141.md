# A shifted disk reverses the weighted Brock comparison

**Independently checked answer**

## Original problem

For M=R^n or H^n, phi=f(d(o,x)) with f nonincreasing concave, Omega with o in its convex hull and |Omega|_phi=|B_R(o)|_phi: does sum_{i=1}^{n} 1/sigma_{i,phi}(Omega) >= n/sigma_{1,phi}(B_R(o)) hold, with equality only for the ball (up to isometry)?

The (n-1)-term version is proved in the source; for phi=0 in R^n the n-term version is Brock's theorem (2001); for phi=0 in H^n only the (n-1)-term version is known (Verma 2006.07876).

[Remark 1.5(6) (the paper's open problem)](https://arxiv.org/abs/2404.07412v1)

## Result

For every $a\ge10^{10}$, use the same density $w(x)=\exp(a|x|^2)$ in the energy, the boundary norm and the volume, on the two domains described below. Then $\sigma_{1,\phi}(\Omega)>\sigma_{1,\phi}(B_R(0))$, and the claimed sum of the first two positive reciprocal eigenvalues is strictly smaller than the claimed lower bound. This answers the original universal assertion in the negative. The hyperbolic-only question is outside this certificate.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
