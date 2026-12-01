# The exact end of the equality branch in Ftouhi's odd polygon Cheeger diagram

[Research question card](../../../problems/graphs-and-geometry/the-exact-end-of-the-equality-branch-in-ftouhi-s-odd-polygon-cheeger-diagram-e13ba8e4-229.md)

## Original problem

For every odd integer N >= 5, let P_N be the class of planar convex polygons with at most N sides, let R_N be the regular N-gon of area 1, and, for x >= P(R_N), define g_N(x) = sup{h(Omega) : Omega in P_N, |Omega| = 1, P(Omega) = x}, where h(Omega) = inf{P(E)/|E| : E is measurable and E subset Omega}. Set f_N(x) = (x + sqrt(x^2 + 4(pi - N tan(pi/N))))/2. Prove that there is a single transition value p_N > P(R_N) such that g_N(x) = f_N(x) for every x in [P(R_N), p_N] and g_N(x) < f_N(x) for every x > p_N; equivalently, establish the paper's intended no-gap assertion c_N = b_N with this endpoint convention.

[Section 1.2, Results on the classes of convex polygons](https://arxiv.org/abs/2501.02281v1)

## Result

At a fixed area 1 and fixed perimeter x the admissible polygons are compact up to translation in the Hausdorff topology. Translate to put the origin in the bodies and use diam≤x/2, Blaschke selection, and continuity of area and perimeter on convex bodies. The limit has area 1 and hence an interior, and it has at most N vertices: pass to a subsequence of lists of at most N vertices with duplicates allowed and take the convex hulls of their limits. Hausdorff continuity of the Cheeger constant in this class follows directly by inclusion. Center an inball of the limit K at the origin with radius r>0. If d_H(K_j,K)≤ε<r, support function bounds imply (1−ε/r)K⊂K_j⊂(1+ε/r)K. Cheeger monotonicity under inclusion and homogeneity give h(K_j)→h(K). Therefore the supremum g_N is attained. By the equality criterion of Eq.(7) an attained value f_N(x) would give an equality witness, and §2 excludes that for x>p_N. For x=p_N the triangle-based construction remains a proper N-gon after adding R and does attain f_N(p_N). This settles the no-gap conjecture, including the endpoint.

## Proof and verification

Original source: Ilias Ftouhi, Complete systems of inequalities relating the perimeter, the area and the Cheeger constant of planar domains, arXiv:2501.02281v1, §1.2 printed pp. 5–6, the bullet following Theorem 5 asking whether c_N=b_N for every odd N≥5, https://arxiv.org/pdf/2501.02281v1#page=6. Journal DOI 10.1142/S0219199722500547. The same question appears in the author's 2021 thesis chapter 2. The equality and strict-inequality ranges meet at an equality endpoint, because equality is attained. Thus the endpoint c_N in the printed strict closed range is read as the infimum of its valid thresholds; the problem statement gives the appropriate endpoint convention explicitly.

**Scope.** 每个奇数 N≥5、每个面积 1 的凸至多 N 边形，原题等号区间无间隙，精确终点 p_N 如下，且 x>p_N 时严格。允许内切平行体的边退化成顶点，正好覆盖端点。

For odd N≥5 write m=(N−1)/2, and define

    T_N=N tan(π/N),
    S_N=2 cot(π/(2N))+tan(π/N),
    P_* =2√(π S_N),
    p_N=(P_*+2T_N)/√(π+P_*+T_N).

We prove that the upper bound f_N(x) in (7) is attained by g_N(x) exactly on [P(R_N),p_N], where R_N has unit area, and the inequality is strict for all larger x.

## 1. Reverse the Cheeger inner-set construction

We use the two precise old inputs. Theorem 10 in Ftouhi (Kawohl–Lachand-Robert), or Kawohl–Lachand-Robert, Pacific J. Math. 225 (2006), 103–118, Theorem 1, gives for a convex plane body Ω the unique t>0 with |Ω_{-t}|=πt², the identity h(Ω)=1/t, and Cheeger set Ω_{-t}+tB, where B denotes the closed unit disk. Ftouhi Eq.(7) and Lemma 16 give the bound f_N for polygons of area 1 and perimeter x, with equality precisely for an equiangular Cheeger-regular N-gon. Cheeger-regular means the Cheeger set meets every side; a zero-length side of the inner set can still give a point of contact, as stated in Kawohl–Lachand-Robert Theorem 3 and the preceding discussion.

Fix N uniformly spaced outward unit normals n_1,...,n_N, and let R be the regular N-gon of inradius 1 with precisely these normals, centered at the origin. Its area is T_N and perimeter 2T_N. Start with any planar convex polygon K of area π whose edge normals are a subset of the n_i, including cases with some missing edge directions. Put Ω=K+R. The support function h_R(n_i)=1, and support functions add. The supporting face of a Minkowski sum is the sum of the supporting faces in that same direction. In the plane the positive-length supporting face directions of the sum thus form the union of those of the summands. Consequently Ω has exactly the N edge normals n_i and

    Ω = ⋂_i {x : n_i·x≤h_K(n_i)+1}.

For these half-plane descriptions, a point x permits a disk of radius 1 inside Ω if and only if each n_i·x≤h_K(n_i). Their intersection is K because the edge directions of K are contained in this list. Hence Ω_{-1}=K; by the exact area π its Cheeger radius is 1. The Cheeger set K+B touches every side of Ω since both supports at n_i equal h_K(n_i)+1 and K+B⊂Ω. Thus Ω satisfies both equality conditions.

Conversely let Ω be any Cheeger-regular equiangular N-gon. Rotate the normal directions to n_i and rescale by its Cheeger radius to make t=1. Let K=Ω_{-1}; it has area π and its edge normals are a subset of n_i, because it is defined by shifting the N side constraints inward by 1. Every contact of K+B with an original side gives h_K(n_i)+1=h_Ω(n_i). As above K+R has exactly the n_i edge directions; the supporting half-plane descriptions then imply Ω=K+R. Thus the equality witnesses up to scaling and rotation are exactly the whole specified fixed-inner-area family. In particular this argument includes the case of a vertex of K supporting Ω's original side after the circle addition.

## 2. Reduce the attainable equality perimeters to one scalar interval

Let P=P(K). Planar perimeter is Minkowski additive (or add the side lengths in the fixed ordered normal fan), giving P(K+R)=P+2T_N. The planar mixed-area identity and h_R(n_i)=1 give

    |K+R|=|K|+2V(K,R)+|R|=π+P+T_N,
    2V(K,R)=∫ h_R(u) dS_K(u)=P,

where S_K is the area measure of the edges. The normalized perimeter of Ω is therefore x(P)=(P+2T_N)/√(π+P+T_N). Its derivative is (π+P/2)/(π+P+T_N)^(3/2)>0. Also P≥2√(πT_N) by the mixed area inequality, with equality for K the area-π homothet of R. This gives x(P_min)=2√T_N=P(R_N).

We now compute the exact largest P for area π and these allowed normals. At unit perimeter the side length vectors ℓ form the compact polytope

    ℓ_i≥0,       ∑_i ℓ_i=1,       ∑_i ℓ_i n_i=0.

The last equality is polygonal closure after rotating the normals by π/2. Conversely every such vector gives a polygon, unique up to translation, by the planar Minkowski existence and uniqueness theorem for the area measure ∑ℓ_iδ_{n_i}. Its hypothesis that the measure is nonzero and not supported on a antipodal pair holds since N is odd and no two n_i are antipodal, while the balance condition forbids support at one direction. Equivalently, concatenate the nonzero ordered edges of the given lengths after the closure relation. The Minkowski sum of two such polygons adds length vectors because each supporting face sums along the same direction. By Brunn–Minkowski the square root of the polygonal area is a concave function of ℓ. Its minimum equals the minimum over vertices of the length polytope: any ℓ is a convex combination of vertices and its value is bounded below by the same combination of their values.

A vertex has at most three positive lengths because otherwise its support admits a nonzero perturbation annihilating the three real affine constraints, and both signs of a small such perturbation stay in the polytope. It has at least three by the oddness condition above. The resulting triangles have normals with successive gaps 2π k_i/N for i=1,2,3, where 1≤k_i≤m and ∑k_i=N by positive balance. Conversely such gaps give a legal triangle. A triangle with those normals is, up to translation and scale, the intersection of their three half-planes at signed distance 1 from its incenter. Its perimeter is 2∑tan(πk_i/N), by summing the two tangent lengths at each vertex, and its area is half its perimeter. Its unit-perimeter area is therefore

    [4∑_i tan(π k_i/N)]^(-1).

The triple (m,m,1) majorizes all the admissible triples: the largest entry is at most m, the two largest sum to at most 2m=N−1, and the total is N. Convexity of tan on (0,π/2) gives the maximum ∑tan =2tan(πm/N)+tan(π/N)=S_N, attained by that triangle. This proves that the minimum area at unit perimeter is 1/(4S_N). Rescaling to area π yields P_* =2√(π S_N), actually attained.

Finally for K of area π, join the maximizing triangle K_* and the area-π regular K_0 by Minkowski interpolation (1−s)K_0+sK_* and continuously rescale the interpolant back to area π. Throughout, its edge normals are a subset of the same n_i and its area before rescaling is positive. Its perimeter is continuous between 2√(πT_N) and P_*. Thus every normalized perimeter between P(R_N) and p_N=x(P_*) is realized by an equality witness of §1 and no other equality normalized perimeter is possible.

## 3. Strictness and the endpoint

At a fixed area 1 and fixed perimeter x the admissible polygons are compact up to translation in the Hausdorff topology. Translate to put the origin in the bodies and use diam≤x/2, Blaschke selection, and continuity of area and perimeter on convex bodies. The limit has area 1 and hence an interior, and it has at most N vertices: pass to a subsequence of lists of at most N vertices with duplicates allowed and take the convex hulls of their limits. Hausdorff continuity of the Cheeger constant in this class follows directly by inclusion. Center an inball of the limit K at the origin with radius r>0. If d_H(K_j,K)≤ε<r, support function bounds imply (1−ε/r)K⊂K_j⊂(1+ε/r)K. Cheeger monotonicity under inclusion and homogeneity give h(K_j)→h(K). Therefore the supremum g_N is attained. By the equality criterion of Eq.(7) an attained value f_N(x) would give an equality witness, and §2 excludes that for x>p_N. For x=p_N the triangle-based construction remains a proper N-gon after adding R and does attain f_N(p_N). This settles the no-gap conjecture, including the endpoint.

## Prior scope and transferable step

Kawohl–Lachand-Robert 2006 Theorems 1/3 https://www.mi.uni-koeln.de/mi/Forschung/Kawohl/kawohl/CheegerConvexR-2.pdf give the exact inner area, Cheeger construction and contact/regularity criterion. Ftouhi §1.2 acknowledges the no-gap issue, and §3.3 proves only an initial interval and a larger threshold; the proposed direct deformation of the original Ω would need to control an implicitly moving Cheeger radius. The replacement here is the fixed polygon summand R after normalizing by that radius. The radius and contact constraints are then exact at every shape in the deformation. The explicit sharp p_N uses the side-length polytope and extremal three directions; it is not supplied by the source's formula (26) for general equiangular polygons. Checked the original version, the author's thesis and official publication, follow-ups under odd/equiangular/Cheeger-regular aliases, and source identifier across GitHub/Lean, MathDB and clawrXiv. No same-contract precedent located. Same-version independent audit pending.
