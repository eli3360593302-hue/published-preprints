# The double-dimer loop density of the uniform honeycomb is 1/27

**Independently checked answer**

## Original problem

Let H be the infinite honeycomb graph, and for each n >= 1 let H_n be its n x n toroidal quotient. Sample two independent perfect matchings of H_n from the uniform dimer measure, superimpose them to form a double-dimer configuration, and let L_n be its number of loop components (with doubled edges not counted as loops). If rho = lim_{n -> infinity} E[L_n]/|V(H_n)|, equivalently the loop density for the limiting double-dimer measure induced by the unique maximal-entropy dimer measure on H, prove that rho = 1/27.

[Section 1.6, Probability](https://arxiv.org/abs/2510.07543v3)

## Result

The centered currents F,G, oriented from white to black, have zero divergence at every vertex. Define dual heights h,k, pinned at one corner of P_n, by taking their increments across oriented dual edges to be F_e,G_e with the sign given by the orientation of the primal edge crossed. The zero divergence gives cochain closure on each dual triangle, hence well-defined heights on the plane. They are independent and have mean zero. Interpolate both affinely on each dual triangle. For adjacent sides in counterclockwise order on a single triangle, the integral of dh∧dk is one half the determinant of their two vectors of increments. Taking a cyclically adjacent pair or a different cyclic starting point gives the same determinant since the three increments sum to zero. The signs assigning primal flux to the counterclockwise side traversal are the same for all three edges at one vertex and are squared out in the determinant. The order (slant right, slant left, vertical) reverses between colors because their vertical edges point in opposite directions. Thus there is one sign ε∈{−1,1} such that, if B_n=Σ_(b∈B∩Λ_n)Y_b, the piecewise affine Stokes identity is
   A_n − B_n = 2ε ∫_(P_n) dh∧dk = 2ε ∮_(∂P_n) h dk.
For the last equality one can sum over triangles, canceling each shared edge integral with its reversed traversal. On an oriented boundary side (x,y) in the dual lattice, its contribution is exactly (h(x)+h(y))/2 times k(y)−k(x).

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
