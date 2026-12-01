# Boolean majority gives a cube map outside the cubical site with connections

[Read the full proof](../../proof-notes/2026-12-01/open-systems/boolean-majority-gives-a-cube-map-outside-the-cubical-site-with-connections-73ea0b5e-e95.md)

**Independently checked answer**

## Original problem

For every n >= 0 let cube^0 be the point 1 and cube^n = arrow Gray-product cube^(n-1), regarded as an object of RDCpx_downarrow, the category of regular directed complexes and their maps. Let C be the category whose objects are the cube^n and whose morphisms are generated under composition by: for every n > 0, 0 <= i <= n-1, and alpha in {+,-}, the coface delta_i^alpha: cube^(n-1) -> cube^n inserting 0^alpha in the (i+1)-st cubical coordinate; for every n >= 0 and 0 <= i <= n, the codegeneracy sigma_i: cube^(n+1) -> cube^n deleting the (i+1)-st coordinate; and for every n > 0, 0 <= i <= n-1, and alpha in {+,-}, the coconnection gamma_i^alpha: cube^(n+1) -> cube^n replacing the adjacent coordinates in positions i+1 and i+2 by the operation gamma^alpha determined by gamma^alpha(0^alpha,c)=gamma^alpha(c,0^alpha)=0^alpha, gamma^alpha(1,1)=1, and gamma^alpha(0^{-alpha},c)=gamma^alpha(c,0^{-alpha})=c for c in {0^-,0^+,1}. The resulting functor C -> RDCpx_downarrow is known to be faithful. Is it full; equivalently, for all n,m >= 0, is every map of regular directed complexes cube^n -> cube^m a composite of these coface, codegeneracy, and coconnection maps?

[Section 9.3](https://arxiv.org/abs/2404.07273)

## Result

, Hadzihasanovic [arXiv:2404.07273](https://arxiv.org/html/2404.07273), Comment 9.3.14. The intermediate cubical site is not full in $\mathbf{RDCpx}_{\downarrow}$. The counterexample is a map $\vec{\square}^3\to\vec{\square}^1$. It pays finality on each signed boundary as required by Definition 6.2.1 and Remark 6.2.2.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
