# Bernstein membership on the double arrow gives an undetermined game

[Research question card](../../../problems/open-systems/bernstein-membership-on-the-double-arrow-gives-an-undetermined-game-67acbd2f-73d.md)

## Original problem

Let A=[0,1] x {0,1} carry the lexicographic order topology (the double arrow space), let B be a Bernstein subset of [0,1], and put Y={\langle x,1\rangle in A:x in B}. Consider the length-omega set-membership game G_omega(Y,A): at each n<omega the Seeker chooses an open set U_n of A, and the Hider chooses either U_n or A\setminus U_n; writing W for the intersection of the Hider's omega many chosen sets, the Seeker wins exactly when W\subseteq Y or W\cap Y=\emptyset. Is this game undetermined, i.e. does neither the Seeker nor the Hider have a winning strategy?

[Conjecture 7.6](https://arxiv.org/abs/2510.05754)

## Result

Theorem 4.3 and the observation before Lemma 4.8 in the same paper give the geometric basis for analysing queries along split fibres and give a Hider strategy for an everywhere mixed colouring. The Bernstein colouring requires the additional argument above, which constructs a perfect set from an alleged Hider strategy. This proves the complete v3 conjecture (and v2 if expressed with the same colour), including adversarial adaptive queries. The different colouring in v1 has mixed fibres over the complement of its Bernstein set; the same proof works over the real-coordinate variant, starting the closed-interval construction by confining the play to a bounded neighbourhood of a projection reachable after the first finite history. This older variant is one conjecture, not another count. Exact-title/source queries and primary successor/code searches found no earlier solution on this pass. The countable game and its perfect-set argument are distinct from the ordinal-sum finite-tree argument for this paper's Problem 7.3.

## Proof and verification

Chiozini–Csernák–Soukup, arXiv:2510.05754v3 [Conjecture 7.6](https://arxiv.org/html/2510.05754v3#S7). The original target is Y={ (x,1) : x∈B } for any Bernstein subset B of [0,1]. The length-ω game on the double arrow A uses open sets as queries; an outcome W is a win for the Hider exactly when W meets Y and A\Y. Both strategies may depend on the full finite history. The conjecture holds.

Write x⁻=(x,0), x⁺=(x,1), and let π:A→[0,1] be the continuous projection. Its fibres in the interior are the adjacent pairs {x⁻,x⁺}. In the full lexicographic convention the endpoint fibres are also pairs; deleting isolated extremes as in another presentation does not change the proof. Write D={x:π⁻¹(x) meets both colours}. On the interior D=B. We use only that D is uncountable and contains no nonempty perfect subset. Either convention at the two endpoints preserves these properties. Every nonempty open interval contains an uncountable perfect subset, and a Bernstein set meets every nonempty perfect subset while containing none. In particular B is uncountable (a countable set can be avoided by a Cantor set inside an interval).

## No Seeker strategy wins

Each open set U in A splits at most countably many adjacent pairs. For each interior x with x⁻∈U and x⁺∉U, choose a rational r<x such that π⁻¹((r,x))⊆U. This exists from an order neighbourhood to the left of x⁻. Two such points cannot share the same r: if r<x<y, the condition for y would include x⁺. Thus this orientation contributes at most a countable set. For the opposite orientation, use a rational r>x and an order neighbourhood to the right of x⁺; the same argument applies with the order reversed. Endpoints add at most two.

A fixed strategy for the Seeker can use only countably many opens, because there are only countably many finite binary answer words and the Seeker's earlier moves are fixed by its strategy. Choose x∈D outside the countable union of split bases. Answer each query with the side containing both x⁻ and x⁺. Their mixed fibre survives all moves, so the strategy loses.

## No Hider strategy wins

Suppose that a Hider strategy H wins against every play by the Seeker. Fix a countable list of allowed queries containing all π⁻¹([0,r)) and π⁻¹((r,1]) for rational r∈(0,1). Every continuation in which all queries of the list eventually occur is called resolving. In such a continuation the outcome has projection containing at most one point, because the half rays separate distinct coordinates. H promises a mixed outcome, so the projection is a singleton x∈D and both points over x survive. Also for every δ>0, after finitely many queries the current cell projects inside the δ-neighbourhood of x. For an interior x this follows by using rational endpoints on both sides, and for an endpoint only the inward rational bound is needed.

For any finite history h consistent with H, let P(h) be the set of these singleton projections over all resolving continuations of h (with arbitrary additional open queries). This set is nonempty, since one may append the entire fixed list, and P(h)⊆D. It cannot be a singleton {x}. In that case append one open order ray separating x⁻ from x⁺, then append the entire list. The resulting singleton projection would have to be x, but the separating ray made that fibre incapable of surviving in both colours. The contradiction uses only one additional legal query.

Starting from the empty history and I_∅=[0,1], construct a binary tree of histories h_s and closed intervals I_s such that the cell at h_s projects into I_s. At a node s choose two distinct points of P(h_s) and resolving continuations attaining them. Choose disjoint closed relative neighbourhoods of these points of diameter at most 2^(−|s|−1), intersected with I_s. On each continuation the finite rational bounds just proved confine the projection to the chosen neighbourhood at some finite stage. Extend further if necessary to ensure that both child histories strictly extend h_s and that each now includes the first |s|+1 queries of the fixed list. These finite extensions define the child histories and intervals. The hypotheses are maintained, including when a chosen point is an endpoint of I_s.

For any infinite binary branch the concatenated histories define an H-play which is resolving. Its singleton projection lies in all intervals on the branch, hence is their unique common point and lies in D. The assignment from the Cantor space of branches to these points is injective by disjoint siblings and continuous by the diameter bounds. Its image is a nonempty perfect subset of [0,1] contained in D, impossible. Thus the Hider cannot win either.

## Source and proof boundary

Theorem 4.3 and the observation before Lemma 4.8 in the same paper give the geometric basis for analysing queries along split fibres and give a Hider strategy for an everywhere mixed colouring. The Bernstein colouring requires the additional argument above, which constructs a perfect set from an alleged Hider strategy. This proves the complete v3 conjecture (and v2 if expressed with the same colour), including adversarial adaptive queries. The different colouring in v1 has mixed fibres over the complement of its Bernstein set; the same proof works over the real-coordinate variant, starting the closed-interval construction by confining the play to a bounded neighbourhood of a projection reachable after the first finite history. This older variant is one conjecture, not another count. Exact-title/source queries and primary successor/code searches found no earlier solution on this pass. The countable game and its perfect-set argument are distinct from the ordinal-sum finite-tree argument for this paper's Problem 7.3.
