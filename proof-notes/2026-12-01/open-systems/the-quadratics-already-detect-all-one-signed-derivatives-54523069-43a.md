# The quadratics already detect all one-signed derivatives

[Research question card](../../../problems/open-systems/the-quadratics-already-detect-all-one-signed-derivatives-54523069-43a.md)

## Original problem

Setting (polynomial reformulation of the stably-normally-split criterion for quasitoric manifolds). A quasitoric manifold M^{2n} is a smooth 2n-dimensional manifold with a locally standard action of the compact torus T^n whose orbit space is a simple convex n-polytope; endowed with its canonical stably complex structure, M^{2n} is totally normally split (a TNS-manifold) if its stable normal bundle is stably isomorphic to a Whitney sum of complex line bundles. Fix integers m >= 1 and d >= 2. Let DOp_R(R^m) be the algebra of differential operators in m variables with real constant coefficients, graded by degree, so that a homogeneous operator D of degree k has the form D = sum over i_1+...+i_m = k of c_{i_1...i_m} (d/dx_1)^{i_1}...(d/dx_m)^{i_m} with real coefficients c_{i_1...i_m}. Let V = V_F(x_1,...,x_m) be a homogeneous real polynomial of degree d (in the geometric case V_F is the volume polynomial of the multifan F of a quasitoric manifold M^{2n}, with d = n and m the number of facets of the moment polytope). For a homogeneous operator D of degree k, the derivative DV = DV_F is a homogeneous polynomial of degree d - k; call it a quadratic form precisely when d - k = 2 (i.e. deg D = d - 2). Say a non-zero homogeneous polynomial takes values of opposite signs if it is not semidefinite, i.e. it attains both a strictly positive and a strictly negative value on R^m. Consider Condition (iii): for every homogeneous D in DOp_R(R^m) of degree k with 0 <= k <= d - 1, if DV is non-zero then DV takes values of opposite signs. Question: Prove or disprove that Condition (iii) -- the opposite-sign (non-semidefiniteness) requirement imposed on ALL non-zero derivatives DV of degrees d, d-1, ..., 1 -- is equivalent to the a priori weaker condition obtained by imposing the opposite-sign requirement ONLY on the non-zero quadratic forms among the derivatives DV_F (those DV of degree 2, arising from operators D of degree d - 2), for every homogeneous real polynomial V = V_F of degree d >= 2 in m variables. Since the direction 'all degrees implies quadratic-only' is immediate, the substantive assertion is the converse: that non-semidefiniteness of every non-zero quadratic derivative DV_F forces non-semidefiniteness of every non-zero derivative DV of every degree, so that the full sign-opposition criterion of Condition (iii) can be verified purely on the quadratic derivatives DV_F, D in DOp_R(R^m).

[Section 6](https://arxiv.org/abs/1802.02176)

## Result

all homogeneous real polynomials $V$ of each degree $d\geq2$ in every finite number $m\geq1$ of variables. The proposed quadratic-only criterion in Solomadin §6 is equivalent to Theorem 6.6(iii). The same proof gives the derivative in Conjecture 6.8, of degree exactly two.

## Proof and verification

**Scope.** all homogeneous real polynomials \(V\) of each degree \(d\geq2\) in every finite number \(m\geq1\) of variables. The proposed quadratic-only criterion in Solomadin §6 is equivalent to Theorem 6.6(iii). The same proof gives the derivative in Conjecture 6.8, of degree exactly two.

[Original author arXiv §6, Theorem 6.6(iii) and Conjecture 6.8](https://arxiv.org/html/1802.02176#S6), [corresponding journal publication](https://www.mathnet.ru/eng/tm3925). All operators below are homogeneous with constant real coefficients. The property of interest is that every nonzero \(DV\), with \(0\leq \deg D\leq d-1\), takes a strictly positive and a strictly negative value. We prove that it suffices to check this for \(d-\deg D=2\).

## A matrix alternative gives the annihilating elliptic operator

Let \(W\subseteq \operatorname{Sym}_m(\mathbb R)\) be the linear subspace of matrices \(A_D\) of the quadratic derivatives, \(DV(x)=x^{\mathsf T} A_D x\) for \(\deg D=d-2\). If every nonzero quadratic derivative takes opposite signs, then \(W\cap\{A\succeq0\}=\{0\}\).

For a direct proof of the strict matrix alternative, use the trace inner product and project the compact convex set \(\{M\succeq0:\operatorname{tr}M=1\}\) orthogonally onto \(W^\perp\). The image is compact and convex and excludes the origin. Let \(S\) be the element of minimum Euclidean norm in that image. Differentiating squared distance to the origin along every segment from \(S\) in the projected set gives
\[
  \operatorname{tr}(SM)\ \geq\ \|S\|_{\rm F}^2>0
       \qquad(M\succeq0,\ \operatorname{tr} M=1).
\]
Taking \(M=ww^{\mathsf T}\) for unit vectors \(w\) shows that \(S\) is positive definite.

Define \(\Delta_S=\sum_{i,j} S_{ij}\partial_i\partial_j\). For every homogeneous \(D\) of degree \(d-2\),
\[
 D(\Delta_S V)=\Delta_S(DV)=2\operatorname{tr}(S A_D)=0.
\]
The homogeneous polynomial \(\Delta_S V\) has degree \(d-2\). A homogeneous polynomial all of whose derivatives of its full degree vanish is zero, since its monomial coefficients are recovered by those derivatives times reciprocal factorials. Thus \(\Delta_S V=0\). This argument includes \(d=2\), where \(D\) can be the identity.

## Return to every derivative and the original nonnegative-form conjecture

Let \(F=DV\) be any nonzero derivative of positive degree. Commutativity of the operators gives \(\Delta_S F=0\). For \(L=S^{1/2}\), put \(\widetilde F(z)=F(Lz)\); the chain rule gives \(\Delta\widetilde F(z)=(\Delta_S F)(Lz)=0\). The mean of \(\widetilde F\) on the unit sphere is \(\widetilde F(0)=0\) by the harmonic mean-value property. It has a nonzero value on that sphere by homogeneity and invertibility of \(L\); continuity forces both signs. In dimension one a harmonic homogeneous nonzero polynomial of positive degree is a nonzero linear function, with both signs as well. Since \(L\) is invertible, \(F\) has both signs. The reverse implication is immediate by restricting the derivative order.

In particular, for any nonzero nonnegative homogeneous \(V\) of degree \(d\geq3\), the full sign condition fails already at \(D=1\), the operator of order zero. Some quadratic derivative is therefore nonzero and one-signed. Replacing its observable operator by its negative if necessary gives a nonnegative quadratic. Its operator order is \(d-2\), strictly between \(0\) and \(d\), as asked in the source's Conjecture 6.8. A nonzero homogeneous odd form cannot be nonnegative on all of \(\mathbb R^m\), so this includes its vacuous odd-degree cases. As usual, a polynomial described as having degree \(d\) is nonzero.

The proof also gives a structural description of the polynomial family asked for in the same paragraph. It consists precisely of the invertible linear changes of variable of homogeneous harmonic polynomials. Necessity is the constructed \(S\). Conversely a positive-definite annihilating \(\Delta_S\) gives the same mean-value proof for all derivatives. For the quasitoric application insert \(V_{\cal F}\) into Theorem 6.5(iv); the original TNS criterion becomes the finite-dimensional feasibility problem \(\Delta_S V_{\cal F}=0,\ S\succ0\). The case of a linear volume polynomial is immediate and does not require this test.

## Source and priority

The published journal index and author version refer to the same Solomadin article; the author's latest arXiv §6 has the full statement. Theorems 6.5 and 6.6 provide the starting criterion, Corollary 6.7 a quantifier-elimination test, and the source only reduces to quadratic forms in its low-dimensional discussion. Searches for the exact named conjecture and its Russian wording, the author's bibliography, later toric work, arXiv, GitHub and Lean did not locate the all-degree criterion or its positive-definite annihilator characterization. The trace-cone alternative and mean-value theorem are standard tools. The quadratic criterion, homogeneous derivative conjecture and characterization are recorded together, with one count.
