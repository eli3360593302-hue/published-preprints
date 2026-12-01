# a negatively curved counterexample to the attractor-hull conjecture

[Research question card](../../../problems/graphs-and-geometry/a-negatively-curved-counterexample-to-the-attractor-hull-conjecture-5355e15e-656.md)

## Original problem

For complete vector fields X in Gamma with nabla_X X=c_X X, a unique global attractor a_X and trajectories that are minimal geodesic segments to a_X, with E={a_X} closed but not geodesically convex: is the geodesic hull Hull_g(E) the invariant control set of Gamma?

Source proves cases on S^3 (and convex E).

[Section 3, General Theorem](https://arxiv.org/abs/2309.03737)

## Result

a negatively curved counterexample to the attractor-hull conjecture.

**Conclusion.** On one complete, simply connected smooth Riemannian four-manifold of strictly negative sectional curvature, four such fields have a unique invariant control set strictly smaller than the geodesic convex hull of their attractors. Taking a closed hull gives the same strict inclusion. Individual minimizing geodesics are unique. The source's narrower round-sphere examples are outside this construction.

## Proof and verification

**Original question.** Rodrigues, San Martin and Santana, [Controllability of SO(1,4) action on S³](https://link.springer.com/article/10.1007/s00498-025-00434-8), Introduction immediately after its description of the general theorem, and §3 Remark 3.2. The explicit general Riemannian conjecture proposes the geodesic convex hull of the attractors as the invariant control set. We keep the dynamical hypotheses of Theorem 3.1, where the attractor set itself was convex, and use a finite family of complete fields, each with a unique globally attracting equilibrium and minimizing geodesic paths to it. Positive finite concatenations are the controls of §2 and include the finite-family setting of Theorems 6.2 and 6.3. The [earlier arXiv version](https://arxiv.org/html/2309.03737v1#S3) precedes the explicit general conjecture in the published version.

**Conclusion.** On one complete, simply connected smooth Riemannian four-manifold of strictly negative sectional curvature, four such fields have a unique invariant control set strictly smaller than the geodesic convex hull of their attractors. Taking a closed hull gives the same strict inclusion. Individual minimizing geodesics are unique. The source's narrower round-sphere examples are outside this construction.

## 1. Preserve exactly the needed families of geodesics

Take standard hyperbolic four-space with its totally geodesic copy \(P\) of \(\mathbb H^3\). Use global Fermi coordinates \((x,s)\in P\times\mathbb R\) with
\[
g_0=ds^2+\cosh^2(s)g_P.
\]
This follows from \((\cosh(s)x,\sinh(s))\) in the hyperboloid model. Use Klein coordinates on \(P\), so its geodesic segments follow Euclidean chords in the open unit ball of \(\mathbb R^3\). Choose four affinely independent points \(a_1,\ldots,a_4\) in the ball and call their closed Klein tetrahedron \(S\). Let \(\lambda_i(x)\) be its affine barycentric coordinates on the chart. Define
\[
\eta_{12}=\lambda_2\,d\lambda_1-\lambda_1\,d\lambda_2,\qquad
\eta_{34}=\lambda_4\,d\lambda_3-\lambda_3\,d\lambda_4 .
\]
Let \(B=\chi\,\eta_{12}\odot\eta_{34}\), with symmetric tensor product and a smooth bump \(\chi\) supported in \(S^\circ\) and equal to one near the barycenter \(x_0\). Since \(d\lambda_j(a_i-x)=\delta_{ji}-\lambda_j(x)\), the factor \(\eta_{34}\) kills \(a_i-x\) for \(i=1,2\), and \(\eta_{12}\) kills it for \(i=3,4\). In particular
\[
B_x(a_i-x,a_i-x)=0,\qquad x\in S,\quad 1\le i\le4. \tag{1}
\]
At \(x_0\) choose \(v\) with \(d\lambda(v)=(1,-1,1,-1)\). Both \(\eta\)'s give \(1/2\), so \(B_{x_0}(v,v)\ne0\).

Choose \(\psi\in C^\infty_c(\mathbb R)\) with \(\psi(0)=1\), and set
\[
g_\varepsilon=ds^2+\cosh^2(s)g_P+\varepsilon s\psi(s)B_x .
\]
For sufficiently small fixed \(\varepsilon>0\), this is uniformly comparable with \(g_0\) and hence complete. The sectional curvatures vary uniformly continuously under the \(C^2\) perturbation on its compact support, and equal \(-1\) off the support. For small enough \(\varepsilon\) they are all negative. The underlying manifold is simply connected, so Cartan–Hadamard gives a unique geodesic between every two points and global exponential coordinates about each point.

The induced metric on \(s=0\) is \(g_P\). There, the ambient normal acceleration of an intrinsic unit-speed geodesic is \(-\varepsilon B(\dot x,\dot x)/2\) in the \(s\) coordinate, since \(\Gamma^s_{ab}=-\tfrac12\partial_s(g_\varepsilon)_{ab}\). Its tangential acceleration vanishes. Thus (1) makes every intrinsic chord from \(x\in S\) to any \(a_i\) an ambient minimizing geodesic. On the other hand, choose two nearby endpoints \(y,z\in S^\circ\) on opposite sides of \(x_0\) along the intrinsic geodesic in direction \(v\). That intrinsic segment has nonzero ambient acceleration at \(x_0\). If the ambient \(y,z\) segment stayed in \(S\), it would be an intrinsic geodesic of \(g_P\) and therefore coincide with the same intrinsic segment. The contradiction shows the ambient segment exits \(S\).

## 2. The exact control set

For each \(i\) put \(X_i=-\nabla_{g_\varepsilon}(d_{g_\varepsilon}(\cdot,a_i)^2/2)\). The flow for every real \(t\) is
\[
\Phi_i^t(x)=\exp_{a_i}\big(e^{-t}\exp_{a_i}^{-1}x\big).
\]
It is smooth even at \(a_i\). Thus the fields are complete, each \(a_i\) is its field's only equilibrium and globally attracts all initial points, and each nonconstant path follows the unique radial minimizing geodesic to \(a_i\). In geodesic radial coordinates the speed is minus the radius, so \(\nabla_{X_i}X_i=-X_i\), including at the equilibrium.

Every positive flow preserves \(S\) by §1. For any initial point \(x\) in the entire manifold, closure of its positive orbit contains \(a_1\) as the limit under \(\Phi_1^t\), and this closure is preserved by each continuous \(\Phi_i^\tau\), \(\tau\ge0\). From \(a_1\) reach any prescribed strictly positive barycentric weights \((b_1,b_2,b_3,b_4)\) by steering successively toward \(a_2,a_3,a_4\). The corresponding Euclidean chord fractions are \(b_2/(b_1+b_2)\), \(b_3/(b_1+b_2+b_3)\), and \(b_4\). Each is strictly below one and can be realized at a finite Riemannian flow time. Thus every positive orbit closure contains \(S\), while the one starting at \(a_1\) equals \(S\). Their intersection is \(S\), the invariant control set under the original definition. Equivalently \(S\) is forward invariant and approximately mutually reachable, and no control set containing \(S\) can include a point outside the orbit closure of \(a_1\).

Any geodesically convex set containing the four attractors contains all of \(S\), by the same chord construction including endpoints. It must then contain the ambient geodesic between \(y\) and \(z\), which exits \(S\). Therefore the invariant control set is strictly smaller than the attractor hull.

**Closest prior work.** Source Theorem 3.1 treats an already convex set of attractors. Theorems 6.2–6.3 treat round-sphere cases. Lytchak–Petrunin [arXiv:2103.15189](https://arxiv.org/abs/2103.15189) show how curved geometry can enlarge geodesic convex hulls and limit geodesics in convex hypersurfaces. That result does not preserve four families of steering chords or establish a counterexample with the dynamics above. Checked the authors' available listings and lecture, arXiv, reference successors, exact and synonymous public GitHub code, issue, PR and commit queries, and a Lean-keyword query. No full same-contract answer was identified.
