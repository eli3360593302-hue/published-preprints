# Strict separation from the convex Makai constant by a shallow slit array

**Independently checked answer**

## Original problem

Let N>=2, let d_Omega(x)=inf{|x-y|:y in partial Omega}, and let lambda_{p,q}(Omega)=inf{integral_Omega |nabla psi|^p dx: psi in C_0^infinity(Omega), integral_Omega |psi|^q dx=1}. For 1<=q<p<infinity, set pi_{p,q}=inf{||u'||_{L^p(0,1)}:u in C_0^infinity(0,1), ||u||_{L^q(0,1)}=1} and C_{p,q}=(pi_{p,q}/2)^p((p-q)/(pq+p-q))^{(p-q)/q}, the sharp constant in the Makai inequality for convex bounded open subsets of R^N; for p=q>1, set C_{p,p}=(pi_p/2)^p, where pi_p=pi_{p,p}. With L^{pq/(p-q)} understood as L^infinity when p=q, define tilde C_{p,q}=inf{lambda_{p,q}(Omega)||d_Omega||_{L^{pq/(p-q)}(Omega)}^p: Omega is a proper open subset of R^N and d_Omega belongs to L^{pq/(p-q)}(Omega)}, and, for 1<=q<=2, define hat C_{2,q} by the same infimum restricted to proper simply connected open subsets Omega of R^2. Is it true that tilde C_{p,q}<C_{p,q} for every p>N and 1<=q<N, that tilde C_{p,p}<C_{p,p} for every p>N, and that hat C_{2,q}<C_{2,q} for every 1<=q<2?

[Section 5](https://arxiv.org/abs/2307.06086)

## Result

All powers of A cancel since 1-p/q+p/r=0. The right side expands as the flat constant minus a strictly positive multiple of h plus o(h), as s>1. For q=p, (2) and (3) give (E0+O(h^s))/(Q0-O(h^s))^p, again the flat constant minus a strictly positive multiple of h plus o(h). One sufficiently small positive h in each case gives the strict inequality on one admissible bounded domain. This proves all three source ranges, with the larger simply connected class stated above.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
