# Ordinary display maps of smooth manifolds are precisely submersions

[Research question card](../../../problems/open-systems/ordinary-display-maps-of-smooth-manifolds-are-precisely-submersions-32468ced-c61.md)

## Original problem

Let Smooth be the category of finite-dimensional smooth manifolds and smooth maps. If q:E→M is a display map, meaning that for every smooth map f:N→M the pullback N×_M E exists in Smooth, must q be a submersion in the usual differential-geometric sense—that is, must the differential d_aq:T_aE→T_{q(a)}M be surjective for every point a∈E? This asks whether the stronger display-map claim holds, beyond the established result that tangent display maps are precisely submersions.

[Section 2.5](https://arxiv.org/abs/2502.20699)

## Result

Ordinary display maps of smooth manifolds are precisely submersions.

Cruttwell–Lanfranchi §2.5, the stronger assertion preceding Lemma 2.30, in the category of finite-dimensional smooth manifolds and smooth maps. Arbitrary domain, target and point. Only the ordinary categorical pullback property is used.

## Proof and verification

**Scope.** Cruttwell–Lanfranchi §2.5, the stronger assertion preceding Lemma 2.30, in the category of finite-dimensional smooth manifolds and smooth maps. Arbitrary domain, target and point. Only the ordinary categorical pullback property is used.

Source: Cruttwell–Lanfranchi, *Pullbacks in tangent categories and tangent display maps*, arXiv:2502.20699v1, Definition 2.1 and §2.5, immediately after Proposition 2.28, currently at https://arxiv.org/html/2502.20699v1#S2.SS5. The same question was asked explicitly by Carchedi at https://mathoverflow.net/questions/71902/is-every-representable-map-a-submersion. Metzler, arXiv:math/0306176v1, Lemma 71 (printed p. 29), states the same theorem. His argument uses the singularity of the set cut out by y²=f(x) to rule out every intrinsically smooth candidate. This inference is invalid: e.g. for f(x)=−x², that categorical pullback is a point with its usual structure. In the linked thread Michor also shows that x²=y³ does give a categorical pullback despite its cusp. Cruttwell–Lanfranchi use functorial preservation by T to prove their narrower Theorem 2.31. Their later cited paper arXiv:2602.15807 treats dimensions/vertical lift; its text does not establish the stronger ordinary pullback criterion. Search of cited follow-ups and equivalent representable-map wording found no earlier complete proof of this exact ordinary-manifold version. The present proof uses a different base-change test and supplies the missing argument.

## Proof

Let q:E→M be a display map and a∈E. Choose a coordinate chart W of M at q(a) with coordinate map ψ to an open subset of R^m and ψ(q(a))=0. Choose a chart U of E at a with q(U)⊂W, coordinates centered at a, and dimension n. Write Q=ψ∘q on U and r=rank DQ(a). For m=0 every derivative into the target is surjective, so take m≥1.

Take an open interval I about zero and an open ball B about zero in R^m small enough that sz belongs to ψ(W) for every (s,z)∈I×B. Use the test map F:I×B→M, F(s,z)=ψ⁻¹(sz). Let P be the ordinary categorical pullback of q along F, with smooth maps to E and I×B. The pullback property applied to a one-point test object gives a unique p above (a,0,0).

Restrict P to the open subset P_U defined by the preimage of U. Its subset P_* given by s≠0 is diffeomorphic to the open set
\[
  \{(x,s)\in U\times(I\setminus\{0\}):Q(x)/s\in B\}.
\]
Indeed, the projection to (x,s) has a smooth inverse by the pullback property applied to the maps x and (s,Q(x)/s) on that open set. The curve specified by x=a and (s,z)=(t,0) is a smooth compatible pair and has a smooth lift to P_U through p. Points with t≠0 therefore lie in P_* arbitrarily close to p in the intrinsic topology of P. Since manifold dimension is locally constant, dim T_p P=n+1. This uses no subspace-topology or regularity claim for the canonical map into the product.

Consider the derivative at p of the smooth map J:P_U→U×I×B with coordinate order (x,s,z). The two sorts of compatible smooth curves (a,t,0) and (a,0,tw), for every w in R^m, show that its image contains every vector (0,σ,w).

For any v∈ker DQ(a), take a smooth curve x_v(t) in U with x_v(0)=a and x_v'(0)=v. Taylor's formula with integral remainder gives Q(x_v(t))=t² b_v(t) with b_v smooth at the origin. On a sufficiently short interval, (x_v(t),t,t b_v(t)) is a smooth compatible pair for the pullback. Its smooth lift passes through p. Its derivative under J is (v,1,b_v(0)). Subtracting (0,1,b_v(0)), already in the derivative image, shows that (v,0,0) is in that image. Thus
\[
 \dim T_pP \ \ge\ \operatorname{rank}dJ_p
  \ \ge\ (n-r)+1+m .
\]
Together with dim T_pP=n+1 this forces r≥m, so q is a submersion at a. The choice of a was arbitrary. The converse is the ordinary smooth fiber-product theorem: submersion coordinates yield the local product pullback charts, and smoothness in these charts gives the categorical property.

The construction proves the stronger pointwise obstruction: for a non-surjective differential at a, this single base change by the smooth scalar-dilation map near (0,0) fails to exist as a smooth categorical pullback. Only genuine compatible curves are differentiated; the argument never requires that the tangent functor preserve the putative pullback.
