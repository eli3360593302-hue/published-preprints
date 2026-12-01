# Diametral matching drift checkpoint

**Partial progress**

## Original problem

Let G be a connected, neither complete nor empty, amply regular graph with parameters (n,d,2,2), where n may be infinite, G is d-regular, every adjacent pair of vertices has exactly 2 common neighbors, and every pair of vertices at graph distance 2 has exactly 2 common neighbors. Must G satisfy diam(G) <= floor(2d/3)?

lambda=mu=2; Huang-Liu-Xia proved diam <= floor(2d/3) for mu>lambda>=1, which excludes this case.

[Section 1, Introduction](https://arxiv.org/abs/2410.21055v3)

## Result

No universal lower bound of three per step can hold on every geodesic subinterval of any fixed length. The distance partition of the icosahedron around a vertex is $1,5,5,1$; its intersection array $\{5,2,1;1,2,5\}$ follows from the two pentagonal belts between antipodes. Consequently $\big(d-L(x_i)\big)_{i=0}^3=(0,4,6,10)$ on any antipodal geodesic. In an $m$-fold Cartesian power (same codegrees by Chen Theorem 3.6), $L$ for distance to the tuple of first endpoints is the sum of the $m$ coordinate drifts. Take all first coordinate steps, then all second coordinate steps, then all third steps. This is a diametral geodesic whose central $m$ successive edges all drop exactly two. The entire path still has $D/d=3/5$, inside the original bound. Any proof by aggregated drift must include distant compensation or choose a special ordering with proof that such ordering exists in the original class. The paid matching identity alone gives $2d\ge2D+\sum s$; the unpaid sufficient estimate is $\sum s\ge D$ over an entire diametral route or a different endpoint argument. Since the distance function and endpoints fix the total $L(a)-L(b)$, reordering can only make an argument for the global sum possible, not alter its value.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
