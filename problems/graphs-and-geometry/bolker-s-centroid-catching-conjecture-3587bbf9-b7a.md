# Bolker's centroid catching conjecture,

**Partial progress**

## Original problem

For every planar convex lamina of positive area, the chance that the closed disk on a diameter whose two endpoints are chosen independently and uniformly contains the centroid is at most 1/3 + log(3)/6, with equality precisely for equilateral triangles.

Arbitrary compact planar convex body with nonempty interior. Centroid of uniform area. Two independent uniform area points. Rotations, translations and similarities leave the probability unchanged; no restriction to polygons, triangles or incenter.

[Math Stack Exchange #5101873, Ethan Bolker answer (October 2025), final explicit conjecture for convex sets, with OP's default centre of mass convention.](https://math.stackexchange.com/a/5101902)

## Result

For first-order fixed-endpoint outward deformations of all three sides, let $h_i$ be the normal cap height divided by the perturbation parameter on side $i$, assumed to converge uniformly to a nonnegative concave function vanishing at both endpoints. The fan decomposition shows that a perturbation at a boundary point changes the numerator of the pair probability by twice the new area times the conditional success probability $H$, up to an error $o(t)$; two new points contribute $O(t^2)$, and points on the zero dot-product boundary form a null section. The normalization subtracts twice the new relative area times $P_\triangle$. For a fixed triangle the probability as a function of its observing point $c$ is differentiable at the origin: given an original $x\ne0$, integrate the opposite halfplane against the uniform triangle law. The line displacement and rotation give a difference quotient bounded by a constant times $1+|x|^{-1}$ for $|x|\ge 2|c|$, with the smaller disk contributing $O(|c|^2)$. For almost every $x$, the bisector at $c=0$ crosses two side interiors and its area is differentiable. Dominated integration gives the derivative, which vanishes by the $2\pi/3$ rotation of the triangle. Thus the first variation remains the same for the actual centroid of each perturbed polygon. The even symmetrization $(h_i(x)+h_i(-x))/2$ on every side is concave, nonincreasing on its positive half and nonconstant for $h_i\not\equiv0$. Its covariance against $H$, which is strictly increasing there, is strictly negative; this follows by writing covariance as one half of the integral of the product of pairwise differences. Therefore every nonzero such outward mode strictly decreases the original probability to first order.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
