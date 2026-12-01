# All promotion orbits for the ribbon (1,1,k,1)

[Read the full proof](../../proof-notes/2026-12-01/paths-and-posets/all-promotion-orbits-for-the-ribbon-1-1-k-1-2a8e0621-a3d.md)

**Independently checked answer**

## Original problem

For every k≥1, the order of ordinary jeu-de-taquin promotion as a permutation of all standard Young tableaux of the four-row ribbon with consecutive row lengths (1,1,k,1) is the coefficient of x^k in x(1+16x−19x²+10x³−2x⁴)/(1−x)^4.

Original connected skew border-strip shape; standard entries [k+3]. Promotion convention from §2.1 (inverting it preserves the requested order).

[Arkiv for Matematik 59 (2021), §6 p.272 displayed ordinary generating function for global promotion order on SYTR(1,1,k,1); arXiv:2007.10478v1 §6](https://archive.intlpress.com/site/pub/files/_fulltext/journals/arkiv/2021/0059/0002/ARKIV-2021-0059-0002-a001.pdf#page=26)

## Result

**Scope and result.** For every $k\ge 2$, promotion has $\binom{k}{2}$ orbits of length $k+2$ and one orbit of length $k^2+k-1$. It follows that the exact order is $(k+2)(k^2+k-1)$. For $k=1$, the shape is a single column with one fixed tableau, so the order is 1. This proves the original generating function and additionally specifies every orbit size.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
