# Piecewise affine approximation of xy — periodic local rigidity

**Result with limited scope**

## Original problem

For every ε>0, let T be a locally finite triangulation of R^2, meaning a countable collection of nondegenerate triangles whose union is R^2, whose distinct members intersect only in a common proper face, and such that every bounded ℓ∞-ball meets only finitely many triangles. Let f:R^2→R be continuous and affine on each triangle of T, and assume ||f−F||∞≤ε for F(x,y)=xy. With triangle density δ(T)=limsup_{ℓ→∞}|{T∈T:T∩Qℓ≠∅}|/ℓ², where Qℓ is a square of side length ℓ, prove or disprove δ(T)≥√3/(8ε). The baseline is that this bound is proved and attained among parallelogram tilings by a continuous approximation with constant vertex deviation f(v)−F(v)=ε/3 and triangle area 8√3 ε/3; the question is whether non-parallelogram continuous triangulations with varying vertex deviations can have smaller density.

[Section 6, Conjecture 6.1](https://arxiv.org/abs/2604.04026v1)

## Result

It remains to examine all zero slacks nearby. The affine subclass with common deviation $d$ spans the resulting two coordinates. Indeed take symmetric period legs with $(a_d-b_d)^2=4(1+d)$ and $a_d b_d=4(1-d)$, so $(a_d+b_d)^2=20-12d$. A common anisotropic coordinate dilation $(x,y)\mapsto(\lambda x,\lambda^{-1}y)$ adjusts $U_x$ and preserves all products and the determinant. This feasible family realizes each nearby pair $(\bar d,U_x)$ at zero slacks. By the uniqueness of the inverse coordinates it is the entire zero-slack family nearby. Its determinant is
$$
 2\sqrt{(1+d)(20-12d)}\le16/\sqrt3,
$$
with equality only at $d=1/3$. Thus the original optimum cannot be improved by small arbitrary periodic perturbation of the embedding and deviations at a fixed period and diagonal grid type. Every nonzero feasible slack yields strict loss locally, and the only nearby equality is the constant-deviation affine family at $d=1/3$ (up to the displayed gauge).

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
