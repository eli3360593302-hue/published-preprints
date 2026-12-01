# A ten-vertex polytope on which both facet indicators misrank the same facet

[Research question card](../../../problems/open-systems/a-ten-vertex-polytope-on-which-both-facet-indicators-misrank-the-same-facet-1e8567e9-ad0.md)

## Original problem

Can one construct a full-dimensional polytope P in R^d, for some integer d >= 3, with facets F_E and F_C (possibly the same facet) such that both indicators give misleading rankings relative to solid-angle strength? Here X is the vertex set of P, C = |X|^{-1} sum_{x in X} x, the extreme-point ratio of a facet F is |X ∩ F|/|X| (larger predicts stronger), its centroid distance is min_{x in F} ||C-x||_2 (smaller predicts stronger), and its solid-angle strength is the fraction of directions from C that meet F. Specifically, can F_E have the largest extreme-point ratio while having the smallest solid-angle strength among P's facets, and F_C have the smallest centroid distance while having the smallest solid-angle strength among those facets?

[Section 9.2](https://arxiv.org/abs/2403.14522)

## Result

, David M. Warme [arXiv:2403.14522v2](https://arxiv.org/pdf/2403.14522v2#page=75), §§3.4, 9.1–9.2. The same facet is uniquely largest in extreme-point ratio, uniquely nearest to the vertex centroid, and uniquely smallest in solid angle from that centroid. This proves the requested simultaneous example in dimension three. It also gives the same misranking under the objective-direction interpretation used in the discussion of §9.

## Proof and verification

**Scope.** David M. Warme [arXiv:2403.14522v2](https://arxiv.org/pdf/2403.14522v2#page=75), §§3.4, 9.1–9.2. The same facet is uniquely largest in extreme-point ratio, uniquely nearest to the vertex centroid, and uniquely smallest in solid angle from that centroid. This proves the requested simultaneous example in dimension three. It also gives the same misranking under the objective-direction interpretation used in the discussion of §9.

## Polytope and both indicator rankings

Let $P$ be the regular hexagon with vertices $(\cos(j\pi/3),\sin(j\pi/3))$, and let $Q$ be the square with vertices $\pm e_1,\pm e_2$ in the plane. Set $r=10^{-4}$ and $R=10/r=10^5$. In $\mathbb R^2\times\mathbb R$, take
\[
 K=\operatorname{conv}((rP)\times\{0\},\ (RQ)\times\{1\}).
\]
The two level faces are exactly the indicated polygons. All ten original vertices remain vertices, since each lies in one of these exposed faces, and they are all the vertices. The vertex centroid is $C=(0,0,2/5)$. The $z=0$ facet $F$ has six vertices, the $z=1$ facet has four, and every lateral facet has at most four. To see this last property, any supporting plane meeting both levels has some unit horizontal outward component $n$ after scaling, and contains precisely the convex hull of the maximizing exposed face of $rP$ and the maximizing exposed face of $RQ$ for $n$ at the two levels. Each plane polygon contributes at most two vertices. A lateral facet is therefore a triangle or quadrilateral and contains at least one full polygon edge. Those are all the facets, since a supporting plane meeting one level only cannot cut out a two-dimensional face unless it is the corresponding level plane. In particular $F$ is the unique EPR winner.

Write $h_P,h_Q$ for the support functions on unit vectors. Both lie in $[1/2,1]$. A lateral supporting plane has equation
\[
 n\cdot x=r h_P(n)+s z,\qquad s=R h_Q(n)-r h_P(n)\ge R/3.
\]
Its distance from $C$ is
\[
 D(n)=\frac{r h_P(n)+(2/5)s}{\sqrt{1+s^2}}>\frac25
\]
because $r h_P(n)\ge r/2$ whereas $(2/5)(\sqrt{1+s^2}-s)\le 3/(5R)<r/2$. Every point of the facet is at least this far from $C$. The upper level face has centroid distance $3/5$, and $F$ has centroid distance $2/5$, attained at its planar center. This proves strict CD misranking once the angles are compared.

## Strict solid-angle comparison

For a planar facet or subregion $T$ of it, the spherical radial projection of its area from the interior point $C$ gives
\[
 \Omega_C(T)=\int_T \frac{\operatorname{dist}(C,\operatorname{aff}(\text{facet}))}{|p-C|^3}\,dA(p).
\]
The Jacobian is the absolute normal component of the radial direction divided by the squared radius. A ray from $C$ hits a given supporting plane at most once. Division by $4\pi$ converts the area into the source's probability normalisation and leaves all comparisons unchanged. For $F$ the projected area is at most $\pi r^2/(2/5)^2<20r^2$.

For a lateral facet containing the edge between $(rp_1,0)$ and $(rp_2,0)$ at the bottom, choose one top vertex $(Rq,1)$ in that facet. Retain the two bottom vertices and the point $1/R$ of the way from the first bottom vertex to the top vertex. The three points lie in the facet, all within distance $2$ of $C$. The horizontal determinant of the two triangle sides is at least $r(h_Q(n)-r/R)>r/3$, since $|p_1-p_2|=1$ and it is perpendicular to $n$. Its actual area is at least the projected area $r/6$, so the facet's solid angle is at least $(2/5)(r/6)/8=r/120$.

If a lateral facet instead contains an upper edge with adjacent square vertices $q_1,q_2$, choose one lower vertex $(rp,0)$ in it and take the triangle with that vertex and the two points $1/R$ along its incident segments to $(Rq_i,1)$. Again its points lie within distance $2$ of $C$. The absolute horizontal determinant $|\det(q_1-(r/R)p,q_2-(r/R)p)|$ is at least $1-2r/R>1/2$. The area is thus at least $1/4$ and its angle at least $1/80$. This bound applies even if both edge types are present. The upper level square contains a triangle with horizontal vertices $0,e_1,e_2$ at $z=1$, area $1/2$, with all points within distance $2$ of $C$; it has angle at least $3/80$. The explicit $r$ gives $20r^2<r/120$, and the latter is below both other lower bounds. Thus $F$ is strictly weakest among every facet, completing both requested rankings with one witness.

## Objective-direction version

For a unit objective $(w,t)$ to maximize at any bottom vertex it is necessary that $r h_P(w)\ge R h_Q(w)+t$, using homogeneous support functions, or $t\le -(R/2-r)\|w\|$. This is a spherical cap about the downward axis, of angular radius at most $1/(R/2-r)<10^{-3}$. Every other facet contains an upper vertex $(Rq,1)$. The objective unit vector $u_q=(q,1)/\sqrt2$ and every unit vector at spherical angular distance at most $10^{-2}$ from it strictly maximize at that vertex: the upper horizontal projection comparison has gap at least $1/\sqrt2-2\cdot10^{-2}>0$ against all other upper vertices, and $w\cdot q\ge1/\sqrt2-10^{-2}$ and $t>0$ beat every lower vertex since $R\gg r$. Consequently each of those facets has an objective-direction region of strictly greater spherical area than the entire direction region of $F$. This pays both readings visible in the original exposition.

## Scope and precedents

[Original §9.1–9.2](https://arxiv.org/pdf/2403.14522v2#page=73) gives separate models for EPR failure and CD failure and leaves their coexistence on one polytope open (final paragraph on printed p.75). The first sentence of §9 uses radial angles about the centroid; the construction also handles the later LP-objective phrasing. The author's abstract/published listings, companion searches by title and author, and exact joint-rank/spherical-solid-angle and GitHub queries did not return the simultaneous same-facet example. The exact two-scale construction and strict global comparisons here address that single question.
