# Seven generic anchor readings determine the ambiguous unordered pair

**Independently checked answer**

## Original problem

Let a*,b*,c*,d*,e*,f*,g*,x*,y* be sufficiently general points of R^3 (seven identified beads and an indistinguishable pair). In the noiseless model (contact = inverse square distance, scale 1) the observed contact from each known bead t* to the pair is 1/‖t*−x*‖^2 + 1/‖t*−y*‖^2. Conjecture 3.4: for (x,y)∈R^3×R^3 at nonzero distance from every known bead, do the seven equations 1/‖t*−x‖^2 + 1/‖t*−y‖^2 = 1/‖t*−x*‖^2 + 1/‖t*−y*‖^2 (t*∈{a*,…,g*}) have exactly the two solutions (x*,y*) and (y*,x*)? (Six beads give finitely many pairs.)

"Sufficiently general" = outside a proper Zariski-closed subset of parameter space; solutions counted in R^3×R^3 (the source evidence counts the degree of the complex ideal).

[Section 3.2, Conjecture 3.4 (arXiv:2301.11764)](https://arxiv.org/abs/2301.11764)

## Result

For distinct true $x_*,y_*$, the differential with respect to the unknown pair, evaluated at the true pair, sends a tangent direction $(h,k)\in\mathbb C^3\times\mathbb C^3$ to the rational function

$$
\frac{2(T-x_*)\mathbin{\cdot}h}{Q_{x_*}(T)^2}
 +\frac{2(T-y_*)\mathbin{\cdot}k}{Q_{y_*}(T)^2}.
$$

If it vanishes identically, multiply through and reduce modulo $Q_{x_*}$. Irreducibility, coprimality with $Q_{y_*}$, and degree one of the numerator imply $h=0$. Reduction modulo $Q_{y_*}$ similarly gives $k=0$. It follows that the anchor evaluation rows in $(\mathbb C^6)^*$ span dimension six, since their common annihilator is zero. Thus some six admissible anchors give a nonzero $6\times6$ Jacobian minor. This is a nonzero rational determinant on the full parameter space, so it is nonzero generically (with the other order of the pair merely permuting the columns). At either root, clearing the denominators multiplies the corresponding rows by nonzero scalars, so their ranks remain six. In the local polynomial ring at each solution, the equations span the maximal ideal modulo its square. Nakayama's lemma then gives the maximal ideal itself. Together with the incidence exclusion, this proves that the generic solution scheme on the denominator-open set is the disjoint union of the two reduced rational points. Equivalently, over the rational function field of the generic anchors and true pair, saturation of the cleared ideal by the product of the unknown denominators has precisely these two reduced points: contraction of the localized ideal discards components supported on the denominator-zero set, and both remaining points avoid it.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
