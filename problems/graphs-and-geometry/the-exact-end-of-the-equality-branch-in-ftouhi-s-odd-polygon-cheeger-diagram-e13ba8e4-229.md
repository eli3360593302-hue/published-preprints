# The exact end of the equality branch in Ftouhi's odd polygon Cheeger diagram

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/the-exact-end-of-the-equality-branch-in-ftouhi-s-odd-polygon-cheeger-diagram-e13ba8e4-229.md)

**Independently checked answer**

## Original problem

For every odd integer N >= 5, let P_N be the class of planar convex polygons with at most N sides, let R_N be the regular N-gon of area 1, and, for x >= P(R_N), define g_N(x) = sup{h(Omega) : Omega in P_N, |Omega| = 1, P(Omega) = x}, where h(Omega) = inf{P(E)/|E| : E is measurable and E subset Omega}. Set f_N(x) = (x + sqrt(x^2 + 4(pi - N tan(pi/N))))/2. Prove that there is a single transition value p_N > P(R_N) such that g_N(x) = f_N(x) for every x in [P(R_N), p_N] and g_N(x) < f_N(x) for every x > p_N; equivalently, establish the paper's intended no-gap assertion c_N = b_N with this endpoint convention.

[Section 1.2, Results on the classes of convex polygons](https://arxiv.org/abs/2501.02281v1)

## Result

At a fixed area 1 and fixed perimeter x the admissible polygons are compact up to translation in the Hausdorff topology. Translate to put the origin in the bodies and use diam≤x/2, Blaschke selection, and continuity of area and perimeter on convex bodies. The limit has area 1 and hence an interior, and it has at most N vertices: pass to a subsequence of lists of at most N vertices with duplicates allowed and take the convex hulls of their limits. Hausdorff continuity of the Cheeger constant in this class follows directly by inclusion. Center an inball of the limit K at the origin with radius r>0. If d_H(K_j,K)≤ε<r, support function bounds imply (1−ε/r)K⊂K_j⊂(1+ε/r)K. Cheeger monotonicity under inclusion and homogeneity give h(K_j)→h(K). Therefore the supremum g_N is attained. By the equality criterion of Eq.(7) an attained value f_N(x) would give an equality witness, and §2 excludes that for x>p_N. For x=p_N the triangle-based construction remains a proper N-gon after adding R and does attain f_N(p_N). This settles the no-gap conjecture, including the endpoint.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
