# Fixed Fréchet means and nonconvergent inductive discrepancy on a tripod

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/fixed-fr-chet-means-and-nonconvergent-inductive-discrepancy-on-a-tripod-88b935cb-37a.md)

**Independently checked answer**

## Original problem

Let (H,d) be any Hadamard space and let (x_n)_{n\in\mathbb N} be any sequence in H. For x,y\in H, write x\oplus_t y for the point at parameter t\in[0,1] on their unique minimal geodesic; define the inductive means by S_1=x_1 and S_{n+1}=S_n\oplus_{1/(n+1)}x_{n+1} for every n\geq1, and define the Fréchet mean b_n=\operatorname*{argmin}_{z\in H} n^{-1}\sum_{k=1}^n d(x_k,z)^2 for every n\geq1. Although S_n and b_n need not coincide in general, must d(S_n,b_n)\to0 as n\to\infty for every such sequence?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 2, Heteroscedastic Laws of Large Numbers; quote: "However, it is an open problem whether d(Sn, bn) → 0 for general sequences of points (xn)n∈N."](https://arxiv.org/abs/2307.06057)

## Result

Fixed Fréchet means and nonconvergent inductive discrepancy on a tripod.

Take a metric tripod by gluing three unit intervals at a shared endpoint $o$, with outer leaves $A,B,C$. Equip it with path-length distance. It is a compact real tree, thus a complete geodesic CAT(0) space. The CAT(0) property follows from the tree triangle comparison: each geodesic triangle is a tripod, obtained from its edge paths by identifying the common initial subpaths, and distances between triangle side points do not exceed those in its Euclidean comparison triangle.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
