# Every positive finite membership number occurs in a countable crowded T₀ space

[Research question card](../../../problems/open-systems/every-positive-finite-membership-number-occurs-in-a-countable-crowded-t-space-873e2f56-334.md)

## Original problem

Let X be a crowded (dense-in-itself) T_0 topological space. For each subset Y of X and each ordinal beta, let G_beta(Y,X) be the game of beta moves in which, at move alpha<beta, the Seeker chooses an open set U_alpha of X and the Hider chooses either U_alpha or X\U_alpha; the outcome is the intersection W of the Hider's choices. The Seeker wins exactly when W is contained in Y or W is disjoint from Y. Define sm(Y,X) as the least beta for which the Seeker has a winning strategy in G_beta(Y,X), and sm(X)=sup{sm(Y,X): Y is a subset of X}. Door spaces have sm(X)=1, while submaximal spaces have sm(X)=2. Does there exist such an X with sm(X)=3? More generally, for every positive integer n, does there exist a crowded T_0 space X with sm(X)=n?

[Problem 7.3](https://arxiv.org/abs/2510.05754)

## Result

For n≥1, put k=2^(n−1) and take the disjoint underlying union of k copies D₀,...,Dₖ₋₁ of D. Call U open if every section U∩Dᵢ is open in Dᵢ and U meeting Dᵢ requires that Dⱼ⊆U for all j>i. These rules are preserved by arbitrary unions and finite intersections. The induced topology on each level is its original ultrafilter topology: extend a relatively open A⊆Dᵢ by adding all higher levels. Thus no point is isolated. Points on different levels are distinguished by final unions of levels; points on the same level are distinguished by extensions of relatively open sets. Hence X is a countable crowded T₀ space.

## Proof and verification

Chiozini–Csernák–Soukup, arXiv:2510.05754v3, Problem 7.3, [primary text](https://arxiv.org/html/2510.05754v3#S7). The question asks for every positive integer n, explicitly including 3. Use their original game: at each move the Seeker chooses an ambient open set, and a play ends in the intersection of the sides chosen by the Hider. Winning means every nonempty resulting cell is monochromatic for the designated subset. This argument allows adaptive choices.

## Space and upper bound

Fix a free ultrafilter p on the nonnegative integers D. Give D the topology whose opens are ∅ and the sets in p. It is T₁, as complements of singletons are cofinite, and crowded, as p contains no finite set. For every subset A of D, one of A and D\A is open.

For n≥1, put k=2^(n−1) and take the disjoint underlying union of k copies D₀,...,Dₖ₋₁ of D. Call U open if every section U∩Dᵢ is open in Dᵢ and U meeting Dᵢ requires that Dⱼ⊆U for all j>i. These rules are preserved by arbitrary unions and finite intersections. The induced topology on each level is its original ultrafilter topology: extend a relatively open A⊆Dᵢ by adding all higher levels. Thus no point is isolated. Points on different levels are distinguished by final unions of levels; points on the same level are distinguished by extensions of relatively open sets. Hence X is a countable crowded T₀ space.

For any target subset Y, n−1 ambient-open queries of the form ⋃_{i≥m} Dᵢ locate the Hider's remaining points in a single level by binary search on the level index (which has k possible values). In this level either Y∩Dᵢ or Dᵢ\Y is relatively open. Extend it by all higher levels and ask one more query. Both resulting cells, intersected with the current level, are monochromatic. Therefore sm(X)≤n.

## Lower bound for every adaptive strategy

Choose Y with Y∩Dᵢ and Dᵢ\Y nonempty for every i. Suppose there were a winning strategy of n−1 moves for this Y. Represent answers by 0 outside the query and 1 inside it. Every point x is compatible with a unique terminal word t(x) in {0,1}^(n−1), by answering according to whether x lies in each successive open set of its own branch. For x on level i and y on a higher level, t(x)≤lex t(y). Indeed, at their first differing move the query is common; an open set containing x must also contain y. This order property does not require nonadaptive queries.

Choose one representative from each level with alternating membership in Y beginning in Y. In any winning tree the consecutive words must differ because adjacent representatives have opposite membership. As the words are lexicographically nondecreasing they are thus strictly increasing and exhaust all k words. In particular the representative from the first level has the all-zero word. Repeat the choice of representatives with alternating membership beginning outside Y. The same argument puts its first representative at the same all-zero word. The Hider can follow that word and its terminal intersection contains both first representatives. This contradicts winning. For n=1 the argument uses the unique empty word and its mixed cell X. A shorter winning strategy would extend to n−1 moves by padding with empty queries, so the lower bound is sm(X)≥n.

Consequently sm(X)=n for all positive integers n. The n=3 witness has four ultrafilter levels. One original problem is answered.

## Source check

The 2026-05-29 version v3 still asks Problem 7.3 without an extra separation axiom beyond the standing T₀ framework. Its topological-sum upper bound in Theorem 3.4 is for a disjoint topological sum, where opens can independently select sections, unlike the cross-level comparisons here. The stated door and submaximal examples give individual small values. Exact title/author and source/problem searches, including code and Lean, found no same-scope answer on this pass. This construction uses the standard free ultrafilter on a countable set in ZFC.
