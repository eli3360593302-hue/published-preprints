# 21813 — Exact finite algebraic determination of the lower (A,P,W) boundary

**Independently checked answer**

## Original problem

Let A(Omega), P(Omega), and W(Omega)=integral_Omega (X^2+Y^2) dX dY denote respectively the area, perimeter, and moment of inertia about the origin of an open convex planar domain Omega with the coordinate axes as two orthogonal axes of symmetry. For every x in (3/pi,1), determine all domains Omega, up to scaling, that minimize y(Omega)=4pi A(Omega)/P(Omega)^2 subject to A(Omega)^2/(2pi W(Omega))=x; equivalently, determine the polygonal optimizers defining the lower boundary L^-(x). This extends the established result that for every x in (0,3/pi] the unique optimizer up to scaling is the rhombus satisfying A(Omega)^2/(2pi W(Omega))=x.

[Section 7.2, The lower boundary L−](https://arxiv.org/abs/2307.11658v1)

## Result

**Result.** For every prescribed $x$ in this range, the exact boundary value and all area-one extremizers are specified below by a finite real-algebraic rule. At most

$$
N_x = 20\left\lceil \frac{2\cdot10^8}{\sqrt{1-x}}\right\rceil
\tag{1}
$$

strict vertices are needed. For every fixed $b<1$, using $N_b$ in the same prescription produces a quantifier-free description jointly in $2\pi x$, the boundary perimeter, and the vertices for every $3/\pi<x\le b$. This answer is algorithmic and the size bound is conservative. It does not supply short names or formulas for the optimal polygon families on successive parameter intervals.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
