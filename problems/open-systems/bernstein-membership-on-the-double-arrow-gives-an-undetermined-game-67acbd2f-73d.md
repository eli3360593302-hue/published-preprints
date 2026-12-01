# Bernstein membership on the double arrow gives an undetermined game

[Read the full proof](../../proof-notes/2026-12-01/open-systems/bernstein-membership-on-the-double-arrow-gives-an-undetermined-game-67acbd2f-73d.md)

**Independently checked answer**

## Original problem

Let A=[0,1] x {0,1} carry the lexicographic order topology (the double arrow space), let B be a Bernstein subset of [0,1], and put Y={\langle x,1\rangle in A:x in B}. Consider the length-omega set-membership game G_omega(Y,A): at each n<omega the Seeker chooses an open set U_n of A, and the Hider chooses either U_n or A\setminus U_n; writing W for the intersection of the Hider's omega many chosen sets, the Seeker wins exactly when W\subseteq Y or W\cap Y=\emptyset. Is this game undetermined, i.e. does neither the Seeker nor the Hider have a winning strategy?

[Conjecture 7.6](https://arxiv.org/abs/2510.05754)

## Result

Theorem 4.3 and the observation before Lemma 4.8 in the same paper give the geometric basis for analysing queries along split fibres and give a Hider strategy for an everywhere mixed colouring. The Bernstein colouring requires the additional argument above, which constructs a perfect set from an alleged Hider strategy. This proves the complete v3 conjecture (and v2 if expressed with the same colour), including adversarial adaptive queries. The different colouring in v1 has mixed fibres over the complement of its Bernstein set; the same proof works over the real-coordinate variant, starting the closed-interval construction by confining the play to a bounded neighbourhood of a projection reachable after the first finite history. This older variant is one conjecture, not another count. Exact-title/source queries and primary successor/code searches found no earlier solution on this pass. The countable game and its perfect-set argument are distinct from the ordinal-sum finite-tree argument for this paper's Problem 7.3.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
