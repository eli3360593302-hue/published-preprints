# Every positive finite membership number occurs in a countable crowded T₀ space

[Read the full proof](../../proof-notes/2026-12-01/open-systems/every-positive-finite-membership-number-occurs-in-a-countable-crowded-t-space-873e2f56-334.md)

**Independently checked answer**

## Original problem

Let X be a crowded (dense-in-itself) T_0 topological space. For each subset Y of X and each ordinal beta, let G_beta(Y,X) be the game of beta moves in which, at move alpha<beta, the Seeker chooses an open set U_alpha of X and the Hider chooses either U_alpha or X\U_alpha; the outcome is the intersection W of the Hider's choices. The Seeker wins exactly when W is contained in Y or W is disjoint from Y. Define sm(Y,X) as the least beta for which the Seeker has a winning strategy in G_beta(Y,X), and sm(X)=sup{sm(Y,X): Y is a subset of X}. Door spaces have sm(X)=1, while submaximal spaces have sm(X)=2. Does there exist such an X with sm(X)=3? More generally, for every positive integer n, does there exist a crowded T_0 space X with sm(X)=n?

[Problem 7.3](https://arxiv.org/abs/2510.05754)

## Result

For n≥1, put k=2^(n−1) and take the disjoint underlying union of k copies D₀,...,Dₖ₋₁ of D. Call U open if every section U∩Dᵢ is open in Dᵢ and U meeting Dᵢ requires that Dⱼ⊆U for all j>i. These rules are preserved by arbitrary unions and finite intersections. The induced topology on each level is its original ultrafilter topology: extend a relatively open A⊆Dᵢ by adding all higher levels. Thus no point is isolated. Points on different levels are distinguished by final unions of levels; points on the same level are distinguished by extensions of relatively open sets. Hence X is a countable crowded T₀ space.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
