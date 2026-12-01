# A height-two-layer circle packing that forces seven common sphere contacts

[Research question card](../../../problems/paths-and-posets/a-height-two-layer-circle-packing-that-forces-seven-common-sphere-contacts-cca66f5c-a5a.md)

## Original problem

Let $G$ be a planar graph circle-packed in $\mathbb{R}^2$ and let $f:V(G)\to\mathbb{Z}$ change by at most one across every edge. Add from each vertex $v$ an edge to a Euclidean-nearest vertex $u$ with $f(u)<f(v)$. Is the resulting graph the tangency graph of a sphere packing in $\mathbb{R}^3$?

As in the source; catalogue text quoted (may lack preceding definitions).

[Open problem 6.8, PDF page 53 (UnsolvedMath AMR-099-0030;](https://www.wisdom.weizmann.ac.il/~itai/stflouraug24.pdf#page=53)

## Result

A negative answer to the full planar-graph formulation of Benjamini Open Problem 6.8. There is a ten-vertex circle packing with heights in {0,1} whose exact closest-lower-center augmentation contains K₃ joined to seven other vertices. It cannot be the tangency graph of a packing by arbitrary positive-radius balls in R³. A locally finite infinite version has a unique closest lower vertex at every vertex, including the original minimum.

## Proof and verification

**Scope.** A negative answer to the full planar-graph formulation of Benjamini Open Problem 6.8. There is a ten-vertex circle packing with heights in {0,1} whose exact closest-lower-center augmentation contains K₃ joined to seven other vertices. It cannot be the tangency graph of a packing by arbitrary positive-radius balls in R³. A locally finite infinite version has a unique closest lower vertex at every vertex, including the original minimum.

## Circle packing and the exact augmentation

Put the disk A of radius one at (1,0) and the disk B of radius one at (−1,0). Their boundaries touch at the origin. Inversion I(x)=x/|x|² takes their interiors to the two open halfplanes on the outer sides of the lines x₁=±1/2. In the strip between the lines, place the eight disks of radius 1/2 centered at (0,2i), i=1,…,8. They are pairwise separated by positive gaps and touch both lines. Their inverse disks D_i have centers and radii
\[
c_i=\left(0,\frac{2i}{4i^2-1/4}\right),\qquad
r_i=\frac{1/2}{4i^2-1/4}.
\]
In particular they are proper positive-radius disks. Inversion preserves disjoint interiors and carries each of the tangencies to a tangency between finite boundaries here. Thus the ten-vertex tangency graph has edge AB and each D_i adjacent to A and B, with no D_i D_j edge.

Set f(D_1)=0 and f=1 at the other nine vertices. The difference of heights on every old edge is at most one. Every height-one vertex has the sole lower vertex D_1, so D_1 is its unique closest lower circle center. From A and B this merely keeps the old edges to D_1. From D_2,…,D_8 it adds all seven edges to D_1. There is no eligible target for the minimum D_1 in the finite example. The resulting graph is the join of the triangle on A,B,D_1 and seven independent vertices.

For an infinite example if every vertex must have an eligible lower target, append unit disks E_j at (2j+1,0), j≥1, with f(E_j)=1−j. This is a tangent ray attached only to A. It is disjoint from the other disks except for the intended tangencies. In particular |(c_i)_1|=0 and r_i<1 whereas all E_j begin at x₁≥2. The original height difference bound persists. For the nine original height-one vertices, distances to their only formerly available target D_1 are at most √(1+(8/15)²)<2. The closest possible E_j is at distance at least 2 from them. So their choices do not change. For D_1 the closest lower vertex is E_2, and for E_j the closest lower vertex is E_(j+1); uniqueness follows from the strictly increasing x coordinates along the ray. The same forbidden ten-vertex subgraph is still present.

## The spherical obstruction applies to arbitrary radii

Suppose A,B,D_1 were realized as three mutually tangent positive-radius balls in R³. Invert about the contact of A and B. Their interiors become disjoint halfspaces bounded by two distinct parallel planes. A further ball tangent to both cannot contain the inversion center even on its boundary. To see this, a ball whose boundary includes the common contact and whose interior is disjoint from A must have its center on the ray from that contact opposite the center of A: equality in the triangle inequality for its center and A's center forces this. Disjointness from B similarly forces the opposite ray, a contradiction. Therefore D_1 and all seven common neighbors invert to ordinary balls between the planes, tangent to both planes. Each has radius exactly half the width of the strip, say R, and their centers lie in its midplane.

All seven common neighbors also touch D_1. Consequently their centers lie on the circle of radius 2R in that midplane about the center of D_1. Distinct centers are separated by at least 2R, since all the balls have radius R and disjoint interiors. In the cyclic ordering, each angular gap is at least π/3 (the chord bound holds for every pair), and their sum is 2π. There can be at most six centers. This contradiction holds even if the supposed neighbors also touch each other. Thus the obstruction is a subgraph obstruction and does not depend on requiring extra noncontacts.

[Musin, Theorem 2.3 and §3.2](https://doi.org/10.1007/s00013-018-1237-2) is a published generalization of this classical Soddy bound. It already supplies the three-contact ceiling. The task-specific return is the explicit planar tangency graph and globally nearest-lower heights forcing seven contacts on one tangent triple. Searches of primary-author material, sphere-packing papers and later preprints, GitHub/Lean and the named problem found the classical obstruction but no prior complete solution of this augmentation contract.
