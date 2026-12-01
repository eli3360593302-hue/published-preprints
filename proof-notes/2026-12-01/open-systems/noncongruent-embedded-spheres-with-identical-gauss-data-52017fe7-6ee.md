# Noncongruent embedded spheres with identical Gauss data

[Research question card](../../../problems/open-systems/noncongruent-embedded-spheres-with-identical-gauss-data-52017fe7-6ee.md)

## Original problem

LetM,M′⊂ R3 be smooth orientable closed surfaces. Suppose there exists a diﬀeomorphism f: M→ M′ which preserved the Gauss curvature and the Gauss map. Does it follow then that M and M′ are congruent?

As in the source; catalogue text quoted (may lack preceding definitions).

[Problem 2.3, PDF page 10 (UnsolvedMath AMR-069-0012;](https://people.math.gatech.edu/~ghomi/Papers/op.pdf)

## Result

Noncongruent embedded spheres with identical Gauss data.

The answer is negative already for smooth embedded oriented 2-spheres. There is even a one-parameter family of pairwise noncongruent examples with pointwise Gauss map and Gaussian curvature preserved under diffeomorphisms, as well as the induced area form.

## Proof and verification

Mohammad Ghomi, [Open Problems in Geometry of Curves and Surfaces](https://ghomi.math.gatech.edu/Papers/op.pdf#page=10), Problem 2.3, §2.3, 2019 revision. The question asks whether a diffeomorphism preserving both the Gauss map and Gaussian curvature of two smooth orientable closed surfaces in $\mathbb R^3$ forces them to be congruent.

**Scope.** The answer is negative already for smooth embedded oriented 2-spheres. There is even a one-parameter family of pairwise noncongruent examples with pointwise Gauss map and Gaussian curvature preserved under diffeomorphisms, as well as the induced area form.

## The surfaces

Let $q=(x,y)\in\mathbb R^2$ and $r=|q|$. Begin with the sphere of radius $2$. Replace its upper hemisphere by the graph $z=h(r)$ where, for $0\le r<2$,
\[
 h(r)=\sqrt{4-(3/2)^2}+\int_r^{3/2}
      \frac{s\chi(s)}{\sqrt{4-s^2}}\,ds .
\]
Here $\chi$ is a smooth cutoff, zero on $[0,1]$, positive on $(1,\infty)$ and one on $[3/2,\infty)$. Then $h$ is a constant $h_0>0$ on $[0,1]$, $h'(r)<0$ for $1<r<2$, and $h(r)=\sqrt{4-r^2}$ for $r\ge3/2$. The replacement is smooth, stays above the lower hemisphere, and agrees with the original hemisphere near the equator, so it gives an embedded sphere, with the outward orientation.

Fix $\rho=1/8$ and let
\[
 \psi(q)=
 \begin{cases}
  \exp[-1/(\rho^2-|q|^2)], & |q|<\rho,\\
  0, & |q|\ge\rho .
 \end{cases}
\]
For $0\le a\le1/4$, define $M_a$ by using $h(r)+\psi(q-(a,0))$ in the upper graph and keeping the lower hemisphere. The bump stays strictly inside the flat patch. These are smooth embedded spheres and they bound nonconvex bodies. For example, the segment from the tip of the bump along a horizontal radial direction in the parameter plane toward a point of the flat disk has points of height $>h_0$ above the flat region and hence outside the body.

## The exact Gauss and curvature comparison

Choose a smooth compactly supported cutoff in the open unit disk in the $q$-plane that is one on an open neighborhood of the union of the closed disks $\overline B_\rho((t,0))$ for $0\le t\le1/4$. Multiply the coordinate $y$ by the cutoff to form a compactly supported Hamiltonian. Its planar area-preserving flow $\phi_a$ at time $a$ equals translation by $(a,0)$ on a neighborhood of $\overline B_\rho(0)$: the vector field $(\partial_y H,-\partial_x H)$ equals $(1,0)$ there along the entire swept portion. It is the identity near and outside the unit circle.

Map the upper graph of $M_0$ to that of $M_a$ by applying $\phi_a$ to the parameter $q$ and taking the point of the new graph over that parameter. Extend by the identity over the lower hemisphere. This is a smooth orientation-preserving diffeomorphism $f_a$ by the graph charts and the identity near the seam. Its restriction near the bump and its boundary is an actual ambient translation. It maps the rest of the flat patch to the flat patch, because $\phi_a$ maps the bump disk onto the shifted bump disk. On the flat part the outward normal is the constant upward vector and the Gaussian curvature is zero on both surfaces. Off the unit disk the map is the identity and the two surfaces agree. It follows everywhere that
\[
 N_a\circ f_a=N_0,\qquad K_a\circ f_a=K_0 .
\]
On the translated part and on the unchanged part the differential preserves the induced area form. On the horizontal flat part it does so because $\phi_a$ preserves planar area. Thus $f_a$ also preserves the induced area form. By comparing through $M_0$ all the surfaces have the same data in this sense.

## Why the spheres cannot be congruent

The locus where the surface has a neighborhood contained in a plane is exactly the open planar annulus
\[
 \{(q,h_0): |q|<1,\ |q-(a,0)|>\rho\}.
\]
To check this, the lower hemisphere and equatorial patch are spherical. In the curved part of the upper radial base the azimuthal second derivative is nonzero: the Hessian of the radial graph in an azimuthal unit direction is $h'(r)/r$. In the bump interior away from its center the same observation applies to $\psi$ about its own center, since its radial derivative is nonzero at each strictly interior positive radius. The center and the two boundary circles have curved points arbitrarily near them, so none has a neighborhood in a plane either. The outer and inner boundary circles of the sole planar open region have distinct radii $1$ and $\rho$, and their centers have distance $a$. An ambient Euclidean isometry would preserve the planar locus, match the circles by radius, and preserve this distance. Hence $M_a$ and $M_b$ are noncongruent when $a\ne b$.

The search included Ghomi's latest problem list and publication page, the exact statement and problem number, Yau's nonconvex Minkowski motivation, and examples concerning nonconvex surface deformation and Gauss-map compatibility. The convex Minkowski uniqueness and isometric-bending literature have different hypotheses. In particular the map here preserves the data even as oriented vector normals, with no reorientation of the Gauss sphere. No earlier exact example for this problem was located in those searches.
