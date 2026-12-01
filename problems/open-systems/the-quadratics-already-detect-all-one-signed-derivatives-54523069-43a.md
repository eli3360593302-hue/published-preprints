# The quadratics already detect all one-signed derivatives

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-quadratics-already-detect-all-one-signed-derivatives-54523069-43a.md)

**Independently checked answer**

## Original problem

Setting (polynomial reformulation of the stably-normally-split criterion for quasitoric manifolds). A quasitoric manifold M^{2n} is a smooth 2n-dimensional manifold with a locally standard action of the compact torus T^n whose orbit space is a simple convex n-polytope; endowed with its canonical stably complex structure, M^{2n} is totally normally split (a TNS-manifold) if its stable normal bundle is stably isomorphic to a Whitney sum of complex line bundles. Fix integers m >= 1 and d >= 2. Let DOp_R(R^m) be the algebra of differential operators in m variables with real constant coefficients, graded by degree, so that a homogeneous operator D of degree k has the form D = sum over i_1+...+i_m = k of c_{i_1...i_m} (d/dx_1)^{i_1}...(d/dx_m)^{i_m} with real coefficients c_{i_1...i_m}. Let V = V_F(x_1,...,x_m) be a homogeneous real polynomial of degree d (in the geometric case V_F is the volume polynomial of the multifan F of a quasitoric manifold M^{2n}, with d = n and m the number of facets of the moment polytope). For a homogeneous operator D of degree k, the derivative DV = DV_F is a homogeneous polynomial of degree d - k; call it a quadratic form precisely when d - k = 2 (i.e. deg D = d - 2). Say a non-zero homogeneous polynomial takes values of opposite signs if it is not semidefinite, i.e. it attains both a strictly positive and a strictly negative value on R^m. Consider Condition (iii): for every homogeneous D in DOp_R(R^m) of degree k with 0 <= k <= d - 1, if DV is non-zero then DV takes values of opposite signs. Question: Prove or disprove that Condition (iii) -- the opposite-sign (non-semidefiniteness) requirement imposed on ALL non-zero derivatives DV of degrees d, d-1, ..., 1 -- is equivalent to the a priori weaker condition obtained by imposing the opposite-sign requirement ONLY on the non-zero quadratic forms among the derivatives DV_F (those DV of degree 2, arising from operators D of degree d - 2), for every homogeneous real polynomial V = V_F of degree d >= 2 in m variables. Since the direction 'all degrees implies quadratic-only' is immediate, the substantive assertion is the converse: that non-semidefiniteness of every non-zero quadratic derivative DV_F forces non-semidefiniteness of every non-zero derivative DV of every degree, so that the full sign-opposition criterion of Condition (iii) can be verified purely on the quadratic derivatives DV_F, D in DOp_R(R^m).

[Section 6](https://arxiv.org/abs/1802.02176)

## Result

all homogeneous real polynomials $V$ of each degree $d\geq2$ in every finite number $m\geq1$ of variables. The proposed quadratic-only criterion in Solomadin §6 is equivalent to Theorem 6.6(iii). The same proof gives the derivative in Conjecture 6.8, of degree exactly two.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
