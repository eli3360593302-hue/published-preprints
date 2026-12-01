# Chen–Santangelo’s branch count for triangulated origami with four boundary vertices

[Research question card](../../../problems/graphs-and-geometry/chen-santangelo-s-branch-count-for-triangulated-origami-with-four-boundary-vertices-5b3a3f69-b0a.md)

## Original problem

For a generic triangulated origami with V_i interior vertices (V_t of them inside triangles, as in the source), with branches defined as real projective solution components of the second-order compatibility equations for vertex heights from an independent self-stress basis: is the number of distinct branches always 2^{V_i−V_t}, each root having multiplicity 2^{V_t}?

Generic flat triangulated sheet; branches near the unfolded state; source §III.A.

[Section III.A, Counting the branches](https://arxiv.org/abs/1706.03869)

## Result

For each combinatorial disk with no separating 3-cycle or boundary diagonal, we construct a square-boundary realization with $2^m$ simple solutions having a nonzero gradient jump along **every** interior edge. The same construction works with any fixed strictly convex quadrilateral boundary. The stronger edge property is important for splitting a vertex.

## Proof and verification

**Original statement.** Bryan Gin-ge Chen and Christian D. Santangelo, *Branches of Triangulated Origami Near the Unfolded State*, [Phys. Rev. X 8, 011034 (2018)](https://doi.org/10.1103/PhysRevX.8.011034), §III.A, Eq. (10), and [arXiv:1706.03869v2 §III.1](https://arxiv.org/html/1706.03869v2#S3.SS1), read with §II.C and Eq. (5). There are four boundary vertices. The original square case excludes a crease connecting opposite boundary corners, which splits it into two rigid triangles. Let \(V_i\) be the number of interior vertices and \(V_t\) the number lying strictly inside triangulated triangular subdisks. We prove that the generic number of distinct real projective second-order branches is \(2^{V_i-V_t}\), each of complex algebraic multiplicity \(2^{V_t}\). Genericity is for each fixed disk triangulation and even with any fixed strictly convex quadrilateral boundary. In particular the conclusion applies on each nonempty open Delaunay realization region of the original square experiment.

**Prior results and use.** Chen–Santangelo §IV proves doubling for the special H1 family, admits the full Eq. (10) as conjectural, and gives the wheel stress and its Lorentzian signature in the appendices. Santangelo’s [2020 author review, Eq. (4)](https://pubs.rsc.org/en/content/articlehtml/2020/sm/c9sm01745c) describes the count as numerical. McInerney et al., [arXiv:2003.01095](https://arxiv.org/abs/2003.01095), treat linear modes of periodic sheets. Dang–Paulino [JMPS 215 (2026), 106732](https://doi.org/10.1016/j.jmps.2026.106732) give first-order force/fold duality. For the combinatorial reduction only we use Cruickshank–Jackson–Tanigawa, [DCG 69 (2023), 192–208](https://doi.org/10.1007/s00454-022-00459-9), Lemma 5.2 ([author version v3, §5](https://arxiv.org/html/2002.08680v3#S5)). Their theorem concerns 3D generic rigidity of other frameworks. The needed new step here is the behavior of the second-order tangent cone at a flat disk when a wheel splits, combined with a simultaneous strictly contracting sign map. Exact title, arXiv ID, Eq. (10) scope, second-order equivalent descriptions and authors’ pages were checked in the journal, preprint and GitHub searches. GitHub files returned bibliographic or elastic-design references, and native issue, PR and commit searches returned no matching answer. No direct full-quantifier prior was located.

## 1. Exact quadratic model

Fix a triangulation of a strictly convex quadrilateral \(D\), with nondegenerate oriented faces and no boundary-to-boundary diagonal. Let \(m\) be the number of interior vertices. Regard the vector \(h\) of heights as a continuous piecewise-affine scalar function on the triangulation. A planar stress is a scalar \(\omega_{ab}\) on each edge with \(\sum_b\omega_{ab}(p_b-p_a)=0\) at each vertex \(a\). The equations of the source are equivalent to
\[
 \sum_{ab}\omega_{ab}(h_a-h_b)^2=0
\]
for a basis of such stresses. The source uses edge-length factors in its force convention, which are absorbed in \(\omega_{ab}\).

Let \(J(x,y)=(-y,x)\). For any piecewise-affine \(\phi\) zero on the boundary, set its outer gradient to zero and define
\[
 \omega_{ab}(\phi)=\frac{J(p_b-p_a)\cdot(\nabla\phi_L-\nabla\phi_R)}
 {|p_b-p_a|^2}.
\]
The gradients differ along \(J(p_b-p_a)\). Summing their jumps cyclically around a vertex gives equilibrium. Zero stress gives a single affine piece on the disk, hence \(\phi=0\). These stresses have dimension \(m\). Indeed a planar infinitesimal motion of a nondegenerate face is a planar rigid motion. The rigid motions agree across shared edges, so the planar rigidity matrix has rank \(2N-3\) for \(N=m+4\) vertices. Euler’s formula gives \(3N-7\) edges, hence stress dimension \(m\). Using the hat function \(\phi_i\) at each interior vertex gives the required basis, with quadrics \(q_i(h)=\sum_{ab}\omega_{ab}(\phi_i)(h_a-h_b)^2\).

Here is an exact form that keeps both the local signature and the effects of subdividing a fan. Put the vertex \(i\) at the origin, and let \(a,b\) be successive neighbors, with angle \(\delta\in(0,\pi)\) and positive determinant \(D_{ab}=\det(a,b)\). Write \(H_a=h_a-h_i,\ u_a=H_a/|a|\), and likewise for \(b\). The hat gradient on this face is \(J(b-a)/D_{ab}\). Its three edge contributions to the stress quadric sum to
\[
 \frac{(H_b-H_a)^2+
  (a\cdot b/|a|^2-1)H_a^2+(a\cdot b/|b|^2-1)H_b^2}{D_{ab}}
 =\cot\delta\,(u_a^2+u_b^2)-2\csc\delta\,u_au_b .
\]
Let \(u(\theta)=g\cdot(\cos\theta,\sin\theta)\) on the angular interval of each face, where \(g\) is its height gradient. This is continuous, has the prescribed endpoint values, and satisfies \(u''+u=0\) within each interval. The last displayed term is \([u u']_{\rm left}^{\rm right}\), or \(\int (u'^2-u^2)\), on that interval. Thus \(q_i(h)=\int_0^{2\pi}(u'^2-u^2)\). In particular
\[
 q_i(h)=\|B_i h\|^2-\ell_i(h)^2,\qquad
 \ell_i(h)=\sqrt{2\pi}\,\bar u ,
 \tag{1}
\]
where the mean-zero part gives a finite-rank positive semidefinite quadratic form by periodic Wirtinger. Its kernel consists of first harmonics. Consequently \(B_i h=0=\ell_i(h)\) exactly when the height is affine across this star. Formula (1) is invariant under adding any globally affine height as far as each quadratic and linear functional \(\ell_i\) are concerned. The positive semidefinite form also annihilates affine heights, so \(B_i\) can be taken to do so.

If \(g_1,\ldots,g_d\) are the face gradients in counterclockwise order around the vertex, the signed double area of their cyclic polygon is \(\sum_j\det(g_{j-1},g_j)=-q_i(h)\). In fact the jump is orthogonal to the radial ray through the shared vertex and the determinant equals \(u_j(u'_+-u'_-)\) there. The same identity holds for an arc capped by a single face, with the capped gradient subtracted. If the angle of the arc is strictly less than \(\pi\), the resulting function \(u\) vanishes at its endpoints. Dirichlet Wirtinger gives
\[
 S_{\mathrm{arc}}=-\int_{\mathrm{arc}}(u'^2-u^2)<0
 \tag{2}
\]
unless all face gradients in the arc equal the cap gradient, in which case \(S_{\mathrm{arc}}=0\). Equivalently, compute \(S_{\mathrm{arc}}\) as the doubled signed area of the ordered arc gradients closed to the gradient of the affine function on the vertex and the two endpoint neighbors.

## 2. One real root per sign choice and no roots at the boundary of the height chart

Choose an affine height gauge with three boundary heights zero. Label the fourth boundary height \(t\) and take the affine chart \(t=1\). Write \(E\) for the \(m\)-dimensional linear space of height differences with all boundary heights zero.

There are positive weights \(w_i\) such that the single form \(\sum_iw_iq_i(d)\) is negative definite on \(E\). It suffices to show this when the quadrilateral is cyclic. An orientation-preserving invertible affine change multiplies all slope-polygon areas by the same positive constant (the determinant of the inverse transpose of its linear part), and preserves their zero sets. For any strictly convex quadrilateral, put the origin at the crossing of the diagonals and use the diagonals as axes. If its corners are \((a,0),(0,b),(-c,0),(0,-d)\), all parameters positive, they lie on the ellipse
\[
 1-x^2/(ac)-y^2/(bd)+(a-c)x/(ac)+(b-d)y/(bd)=0.
\]
An affine change maps this ellipse to a circle.

For a cyclic quadrilateral with circumcenter \(o\) and radius \(R\), assign to each vertex the value \(R^2-|p_i-o|^2\) and take the piecewise-affine interpolant \(\phi\). Boundary values are zero and the interior values \(w_i\) are positive. Its gradient on a triangle is \(2(o-c_T)\) for triangle circumcenter \(c_T\). On an interior edge the stress is \(-(\cot\alpha+\cot\beta)\), for the two opposite angles. For \(d\in E\) the boundary edge terms vanish, and the elementary cotangent energy identity on each triangle gives
\[
 \sum_i w_iq_i(d)=-\sum_T\sum_{ab\subset T}\cot(\angle_{T\setminus ab})(d_a-d_b)^2
 =-2\sum_T |T|\,|\nabla d|_T^2 <0\qquad(d\ne0).
 \tag{3}
\]
The equality follows, for example, by writing \(d\) in barycentric coordinates and computing the dot products of their constant gradients. This does not require individual cotangents to be positive.

Let \(L(d)=(\ell_i(d))\). By (1)–(3), \(L\) is invertible on \(E\), and for a constant \(\kappa<1\),
\[
 \sum_iw_i\|B_i d\|^2\le\kappa^2\sum_iw_i|\ell_i(d)|^2
\]
there. The same inequality holds for complex \(d\) on replacing both norms by their Hermitian versions, by applying the real inequality to real and imaginary parts. If a complex height difference satisfies \(q_i(d)=0\) for all \(i\), (1) there reads \(\ell_i(d)^2=\sum_j(B_id)_j^2\). Taking absolute values and summing contradicts the strict inequality unless \(d=0\). Therefore all complex projective roots are in the chart \(t=1\). Being a projective algebraic set disjoint from a hyperplane, the root set is finite. Projective Bézout gives total length \(2^m\).

In the affine chart, use \(x=L(h)\) as affine coordinates and write \(h=h(x)\). For each \(\sigma\in\{-1,1\}^m\), the map
\[
 x\mapsto (\sigma_i\|B_i h(x)\|)_i
\]
has Lipschitz constant at most \(\kappa<1\) in the weighted Euclidean norm. The reverse triangle inequality for each norm proves this using (3) on \(h(x)-h(y)\). There is exactly one fixed point per sign. To infer distinctness it remains to rule out zero \(\ell_i\) at roots in the generic disk with no separating triangular subdisk. Multiple signs can describe a common root only at a flat star. At a root with no flat star, all \(\|B_i h\|\) are nonzero, the signed map is differentiable there with derivative norm less than one, and the chart Jacobian of the quadrics is invertible by differentiating (1).

## 3. Distinctness in the disk after the triangular subdisks are removed

For each combinatorial disk with no separating 3-cycle or boundary diagonal, we construct a square-boundary realization with \(2^m\) simple solutions having a nonzero gradient jump along **every** interior edge. The same construction works with any fixed strictly convex quadrilateral boundary. The stronger edge property is important for splitting a vertex.

Add a vertex \(x\) outside the disk, with four new triangles along the boundary, obtaining an abstract triangulation of the sphere. It is 4-connected because all its 3-cycles are facial. If \(m>1\), it has at least seven vertices. Apply Lemma 5.2 of Cruickshank–Jackson–Tanigawa to an external face containing \(x\). It gives a 4-connected contraction of an edge with neither end in that face, in particular not at \(x\). This edge cannot join two boundary vertices since \(x\) would then have degree three in the 4-connected contraction. The resulting triangulation of the disk has the same four boundary vertices, no separating 3-cycle, and no boundary diagonal because a boundary diagonal would form a nonfacial 3-cycle with \(x\). Contracting a triangulation edge on no nonfacial 3-cycle identifies precisely the two incident triangles and the two pairs of edges to their opposite vertices. We use the inverse vertex split.

For \(m=1\) the disk is the four-spoke wheel. Choose its hub so no pair of spokes is collinear. Neither root has a flat hub because the normalized boundary heights are not affine. Therefore the two sign roots are distinct and simple. If an interior gradient jump vanished at either root, its gradient polygon would have at most three sides after zero jumps are removed. A closed triangle of area zero has collinear sides, and a closed polygon of two nonzero sides also requires parallel sides. All nonzero jump vectors are orthogonal to distinct, nonparallel spokes. Thus losing a jump would force all jumps to vanish, again impossible.

Now choose a realization of the contracted disk with the stronger edge property, noncollinear triples and simple roots. Such a perturbation is possible because simplicity and nonzero jumps for all its finitely many projective roots hold on a neighborhood. Write \(p=0\) for the old vertex to be split, and \(a,b\) for the distinct opposite vertices of the two incident triangles of the contracted edge. In the splitting, one vertex stays at \(p\); the new vertex is at \(\varepsilon d\) with \(\varepsilon>0\) small. If \(p\) is boundary, the boundary vertex stays at \(p\). Labels can be chosen so the fan handed to the new vertex runs from \(a\) to \(b\) counterclockwise, with triangles of the small edge having orientations \((\varepsilon d,p,a)\) and \((p,\varepsilon d,b)\). Choose a direction in the open arc determined by \(\det(a,d)>0\) and \(\det(d,b)>0\). If \(p\) is on the boundary this arc lies in its interior angle. All other triangle orientations persist. For small \(\varepsilon\) this is an embedded straight triangulation. One way to see the last point is to use the fixed convex boundary and the degree at a point off the image of the edges. All positively oriented face interiors contribute \(+1\), and boundary winding is one inside and zero outside.

Use old heights and one new real variable \(z\), putting \(h_{\mathrm{new}}=h_p+\varepsilon z\). Face gradients in the split equations have analytic continuations to \(\varepsilon=0\) in these coordinates. This is immediate for nonsliver faces. The sliver next to \(a\) has gradient \(G_a\) given exactly by \(G_a\cdot a=h_a-h_p,\ G_a\cdot d=z\), and likewise for \(b\). Write \(c\) for the affine gradient through the old heights at \(p,a,b\), \(A=Ja,\ B=Jb\), \(z'=z-c\cdot d\). Then
\[
 G_a=c+A\,z'/(A\cdot d),\qquad
 G_b=c+B\,z'/(B\cdot d).
 \tag{4}
\]
Each remaining old fan gradient tends to its corresponding old gradient. In the signed area equation at \(a\), if \(a\) is interior, the sliver \(G_a\) is inserted between two old gradients on the same affine line \(G\cdot a=h_a-h_p\). Inserting a point on that line leaves the determinant sum unchanged, since \(\det(u,g)+\det(g,v)=\det(u,v)\) for three collinear points \(u,g,v\). The same argument works at \(b\). If \(p\) was interior, add the two equations of the split vertices to recover the old equation at \(p\) at \(\varepsilon=0\). Their directed common gradient-polygon connector cancels, and at either endpoint the intermediate points lie on the same line as above. If \(p\) was on the boundary there was no equation at \(p\). All the old equations are thus present at \(\varepsilon=0\) and are independent of \(z\).

At a fixed old root, the limiting signed double area at the new vertex is
\[
 S_{\rm new}+\det(G_b-c,G_a-c)
   =S_{\rm new}-\frac{\det(a,b)}{(A\cdot d)(B\cdot d)}(z')^2 ,
 \tag{5}
\]
where \(S_{\rm new}\) is the old arc area capped with gradient \(c\). This follows by translating the polygon by \(-c\); the line segments to the old end gradients have zero determinant. The coefficient of \((z')^2\) has the sign of \(\det(a,b)\) because its denominator is negative. If the new arc is shorter than \(\pi\), (2) gives \(S_{\rm new}<0\). Indeed it contains at least one intermediate spoke because the new interior vertex has degree at least four, so the old arc has a nonzero gradient jump along that old internal spoke. If the new arc is longer than \(\pi\), \(p\) was interior, and the complementary arc is shorter than \(\pi\). The complementary arc also contains an intermediate internal spoke because the vertex that stays at \(p\) is interior of degree at least four. Its capped area is strictly negative, and the old zero area equation says that the two capped areas sum to zero. Thus \(S_{\rm new}>0\). The \(180\)-degree case is excluded by the choice of old coordinates. In both cases (5) has two real distinct roots with \(z'\ne0\).

The limiting full chart Jacobian is block triangular after the equation addition above, with the invertible old Jacobian and the nonzero \(z\) derivative of (5). The real analytic implicit function theorem continues both roots from every old root to all small \(\varepsilon>0\). They stay distinct and simple, achieving the Bézout count. Old interior jumps away from the split persist by gradient convergence. The central edge has nonzero limiting jump \(G_a-G_b\) by (4), since \(A,B\) are nonparallel and \(z'\ne0\). At \(a\) the new jumps compare \(G_a\) to old adjacent gradients, using only those comparisons along interior edges. A squared coefficient of \(G_a-c\) in the direction \(A\) is a fixed nonzero factor times \((B\cdot d)/(A\cdot d)\) at either root of (5). It varies nontrivially with \(d\) along the admissible arc. So one can avoid equality to any old adjacent gradient for either root, simultaneously over finitely many old roots. The reciprocal ratio gives the same conclusion at \(b\). This completes the induction.

Finally, the original \(m\) projective equations and the gradient-jump conditions have rational coefficients in the planar placement coordinates with nonvanishing oriented face determinants as denominators. The set of parameters with a projective singular root, or a root with any zero interior edge jump, is algebraic relative to this open set. Indeed each bad property is a closed incidence condition with homogeneous projective height variables, and its projection is closed by projectivity. For singularity one can use the rank of the homogeneous height Jacobian. The exhibited realization has no such bad roots even over \(\mathbb C\) because it achieves \(2^m\) simple real roots. Thus the bad locus is proper for the fixed triangulation and fixed convex boundary. On its complement all fixed-point solutions of Section 2 have nonflat stars and are distinct.

## 4. Returning rigid triangular subdisks and the multiplicities

Remove the interiors of the maximal separating triangular subdisks and keep each of their boundary 3-cycles as a triangular face. Their interiors are disjoint and the resulting disk is of the type in Section 3. The deleted interior vertices are precisely the \(V_t\) counted by the source. Denote the core height variables by \(y\). Inside each deleted subdisk with \(r\) interior vertices, subtract the affine function of its three corner heights and call the \(r\) residual heights \(u\). The \(r\) inner wheel equations of the original disk in these variables are just the inner wheel equations on that triangular disk with zero boundary heights. They are homogeneous in \(u\) and independent of \(y\), by the stress equilibrium or (1). The strict estimate (3) applies to this triangular disk, since three corners are cyclic, as do (1) and its Hermitian consequence on the boundary-zero space. These equations therefore have only the origin as a common complex zero. Their homogeneous complete-intersection algebra has length \(2^r\).

Setting all residual variables to zero reproduces the core equations, because all gradients in a deleted triangle are copies of its one affine gradient. At each simple core root, the core equations of the original system still have invertible \(y\) Jacobian at \(u=0\). The holomorphic implicit function theorem eliminates \(y\) locally with no further condition on the residual variables other than their inner wheel equations. Hence that root’s multiplicity is the product of the triangular lengths, \(2^{V_t}\). All original projective roots are in the same normalized height chart by Section 2, and all residual variables at any such root vanish as just proved. There are thus exactly \(2^{V_i-V_t}\) distinct roots, all real, each with the claimed multiplicity.

For the interpretation as actual local curves, the core’s planar rigidity matrix permits solving \(2N-3\) independent edge-length equations for the in-plane displacements after fixing the in-plane rigid gauge. The remaining constraints are analytic in the heights, with leading homogeneous terms an invertible linear combination of the stress quadrics, by taking the quadratic expansion of the length constraints and projecting to the stress cokernel. After the blow-up \(h=t(0,0,0,1,y)\) in height coordinates and division by \(t^2\), simplicity and the implicit function theorem give one analytic curve through every core direction and no other germ. A sequence of nonzero heights determines a projective limiting direction of the quadratic system by compactness; no limiting direction is outside the normalized chart. The triangular subdisks extend by barycentric interpolation. Conversely they remain planar in every actual folded configuration: distances from a point to each of its three corner images are no larger than the corresponding flat distances by piecewise isometry along line segments. After aligning the corner triangle, weighting the three squared inequalities by that point’s barycentric coordinates forces the squared distance to its flat location to be zero.

**Reusable statements.** The source of the contraction is a positive combination of the local wheel forms that equals the negative Dirichlet energy on boundary-zero heights. It gives a unique solution for every prescribed sign in the normalized chart, and rules out complex roots at infinity. A coincidence of different signs still requires a flat star. The independent vertex-splitting argument gives generic simple roots after excision of triangular blocks; the same finite-geometry operations do not imply this for a larger number of boundary corners.
