# Preservers of unbounded proper ultrametrics

[Read the full proof](../../proof-notes/2026-12-01/open-systems/preservers-of-unbounded-proper-ultrametrics-fdf79935-37f.md)

**Independently checked answer**

## Original problem

Let A be the class of all unbounded ultrametric spaces (X,d) such that every bounded closed subset of X is compact. For a class C of semimetric spaces, write P_C for the set of all functions f:[0,∞)→[0,∞) such that (X,f∘d) belongs to C for every (X,d) in C, where (f∘d)(x,y)=f(d(x,y)); let CU be the class of compact ultrametric spaces. Prove or disprove that P_A consists exactly of those f in P_CU satisfying lim_{t→+∞}f(t)=+∞.

[Section 5](https://arxiv.org/abs/2401.15922)

## Result

**Proof.** For necessity, fix any nonempty compact ultrametric core $(K,d)$. Choose $0<r_1<r_2<\cdots$ with $r_1>\operatorname{diam}K$ and $r_n\to\infty$. Extend $K$ by new points $q_n$ at distance $r_n$ from every core point, with $d(q_i,q_j)=\max(r_i,r_j)$ for different tail indices. This is an ultrametric by direct inspection of triples. Every bounded subset is contained in $K$ and finitely many tail points, a compact union. The extended space is proper and unbounded. Applying a presumed $f\in P_{\mathcal A}$ shows that every compact core has an ultrametric after composition, as a subspace of the transformed extension. Taking one-, two- and three-point cores gives $f(0)=0$, $f(t)>0$ for $t>0$, and $f(s)\le f(t)$ for $0<s<t$ from the triple with distances $(s,t,t)$. Hence $f$ is nondecreasing. In the transformed extension the core is bounded by $f(\operatorname{diam}K)$ and is closed because each tail point is separated from it by at least $f(r_1)>0$. Properness of the transformed extension implies that the core is compact for its transformed ultrametric. As the core was arbitrary, $f\in P_{\mathrm{CU}}$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
