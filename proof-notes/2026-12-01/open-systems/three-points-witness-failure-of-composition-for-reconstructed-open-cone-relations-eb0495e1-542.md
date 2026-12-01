# Three points witness failure of composition for reconstructed open-cone relations

[Research question card](../../../problems/open-systems/three-points-witness-failure-of-composition-for-reconstructed-open-cone-relations-eb0495e1-542.md)

## Original problem

For every locale X and every pair of arbitrary-join-preserving maps u,d: ΩX → ΩX satisfying, for all A,B ∈ ΩX, u(A) ∧ B ≤ u(A ∧ d(B)) and A ∧ d(B) ≤ d(u(A) ∧ B), define R_{u,d} ↪ X×X by Ω(R_{u,d}) = (ΩX ⊗ ΩX)/∼, where A⊗B ∼ C⊗D exactly when u(A)∧B = u(C)∧D and A∧d(B) = C∧d(D). Is the known inclusion R_{u,d}∘R_{u,d} ⊆ R_{u∘u,d∘d} always an equality; if not, give an explicit locale X and such a pair (u,d) for which the reverse inclusion fails?

[Remark 10.12](https://arxiv.org/abs/2605.04038)

## Result

Three points witness failure of composition for reconstructed open-cone relations.

Strict inclusion $R_{u,d}\circ R_{u,d}\subsetneq R_{u^2,d^2}$ for an explicitly given finite locale and parallel, arbitrary-join-preserving $u,d$. The proper inclusion is verified for the original localic constructions.

## Proof and verification

Counterexample to the suggested equality in Nesta van der Schaaf, [arXiv:2605.04038v2, Remark 10.12, printed p. 40](https://arxiv.org/pdf/2605.04038v2#page=40). This is separate from the Egli–Milner question from Remark 11.12.

**Scope.** Strict inclusion $R_{u,d}\circ R_{u,d}\subsetneq R_{u^2,d^2}$ for an explicitly given finite locale and parallel, arbitrary-join-preserving $u,d$. The proper inclusion is verified for the original localic constructions.

## Maximal open-cone relation on a finite poset

Use upward-closed sets as the opens of a finite poset $P$. A sublocale of this finite locale is an induced subposet of $P$ on a subset of its points. Indeed finite frames are spatial, and a surjection of frames induces an order-reflecting injection on points because every open in the domain locale is a restriction of an ambient open. Conversely, a subset with induced order has a surjective restriction homomorphism because every upset in the subset extends by upward closure. The same finite poset description gives the product, pullback and image of a finite relation, so composition of these finite localic relations is ordinary relational composition on their point sets with the induced order.

For a relation $T\subseteq P^2$ whose source and target projections are open, write $u_T(A)=T[A]$ and $d_T(B)=T^{-1}[B]$ on open sets, using actual direct and inverse images of subsets by the relation. They are open because the projections are open and are exactly the localic cone maps: the direct-image of an open under an open continuous map is left adjoint to inverse image on opens. Both preserve arbitrary joins, and parallelness follows by using the same pair witnessing $y\in u_T(A)\cap B$ to put its first coordinate in $A\cap d_T(B)$, and by the corresponding reverse-coordinate argument.

Define
$$
 T^\sharp=\{(x,y): y\in u_T(\uparrow x),\ x\in d_T(\uparrow y)\}.
\tag{1}
$$
For any relation with open projections whose two cones are bounded above by those of $T$, each pair must pass (1). Conversely $T^\sharp$ is an open-cone relation with exactly the same cones as $T$. Its two conditions respectively supply a pair $(a,y)\in T$ with $a\ge x$ and a pair $(x,b)\in T$ with $b\ge y$. To lift $x$ to $x'\ge x$, use openness of the source projection of $T$ on the pair $(x,b)$, giving $(x',b')\in T$ with $b'\ge b\ge y$, and hence the required pair in $T^\sharp$. The target lift follows from $(a,y)$ by openness of the target projection. This lifting condition is equivalent to openness of a monotone map between finite posets, by applying the map to principal upsets. If $(x,y)\in T^\sharp$ and $x\in A$ for an upset $A$, the witness $(a,y)\in T$ has $a\in A$, hence introduces no new point in the cone image of $A$. The other cone works the same way, and inclusion $T\subseteq T^\sharp$ proves both reverse inequalities. Thus, by the maximality of the frame-quotient relation in the source's Corollary 8.5, $T^\sharp$ represents exactly $R_{u_T,d_T}$.

## Witness

Let $P=\{a,b,c\}$ with $a<b$ and $c$ incomparable to both. Take
$$
 T=\{(a,b),(b,b),(b,c),(c,a),(c,b)\}.
$$
The only strict lift for the first coordinate comes from source $a$ and is paid by $(b,b)$ above $(a,b)$. The only strict lift for the second coordinate starts at target $a$ and is paid by $(c,b)$ above $(c,a)$. Thus both projections are open. Its cone maps on the principal upsets, which generate all opens by joins, are
$$
\begin{array}{c|cc}
 V & u_T(V)&d_T(V)\\ \hline
 \uparrow a=\{a,b\}&\{b,c\}&P\\
 \uparrow b=\{b\}&\{b,c\}&P\\
 \uparrow c=\{c\}&\{a,b\}&\{b\}.
\end{array}
$$
Equation (1) gives exactly the five pairs of $T$, so $R_{u,d}=T$ for $u=u_T,\ d=d_T$.

Squaring $T$ gives
$$
 T^2=\{(a,b),(a,c),(b,a),(b,b),(b,c),(c,b),(c,c)\}.
$$
Its projections are open, either by the same finite lifting test or by Proposition 10.8 in the source. Its cones are $u^2,d^2$ by direct images under composition. Yet (1) adds $(a,a)$ to $T^2$: $(a,b)$ and $(b,a)$ lie in $T^2$ with $b\ge a$, witnessing the two conditions independently. The pair $(a,a)$ itself is not in $T^2$ since the only $T$-successor of $a$ is $b$ and $b$ has no edge to $a$. Therefore the localic relation $R_{u^2,d^2}=(T^2)^\sharp$ strictly contains $R_{u,d}\circ R_{u,d}$.

The original Counterexample 10.10 does not suffice, because its relation need not already be the frame-quotient reconstruction of its own cones. Here the explicit table gives exactly that fixed-point condition before composition. The original v2 explicitly leaves Remark 10.12 open. The related thesis [*Towards point-free spacetimes*, arXiv:2406.15406](https://arxiv.org/abs/2406.15406) studies localic orders and cones, and targeted exact-source, author and public code checks did not locate this fixed-point composition answer.
