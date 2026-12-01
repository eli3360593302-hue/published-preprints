# Every countable ordinal is a point-separating number

[Research question card](../../../problems/open-systems/every-countable-ordinal-is-a-point-separating-number-47c71a75-ca7.md)

## Original problem

For a T₀ topological space X, let ps(X) be the least ordinal β such that Seeker has a winning strategy in the length-β point-separating game: at each stage α<β Seeker chooses an open set Uα⊆X, Hider chooses either Uα or X∖Uα, and Seeker wins exactly when the intersection of all sets chosen by Hider has at most one point. It is known that for every ordinal α≤ω² there is a 0-dimensional T₂ space X with ps(X)=α. Does there exist a T₀ topological space X whose point-separation number satisfies the ordinal inequalities ω²<ps(X)<ω₁, where ω₁ is the first uncountable ordinal?

[Problem 1.2](https://arxiv.org/abs/2510.05754)

## Result

Yes in ZFC. Every countable ordinal occurs, even for $T_1$ spaces. In particular, the example below with $\kappa=\omega$ and $m=1$ has exactly $\operatorname{ps}=\omega^2+1$. We use the original game, with arbitrary open queries and with a winning intersection of size at most one.

## Proof and verification

**Original problem.** Lucas Chiozini, Tamás Csernák and Lajos Soukup, *Cut-and-choose games in topological spaces*, arXiv:2510.05754v3, Problem 1.2, https://arxiv.org/pdf/2510.05754v3#page=4. Do any \(T_0\) spaces have point-separating number strictly between \(\omega^2\) and \(\omega_1\)?

**Scope.** Yes in ZFC. Every countable ordinal occurs, even for \(T_1\) spaces. In particular, the example below with \(\kappa=\omega\) and \(m=1\) has exactly \(\operatorname{ps}=\omega^2+1\). We use the original game, with arbitrary open queries and with a winning intersection of size at most one.

## The topology

Let \(C=2^{\mathbb N}\) with its usual Cantor topology, \(\kappa\) a countable ordinal, \(m\) a nonnegative integer, \(D=\{0,1\}^m\), and \(X=C^\kappa\times D\) as a set. For a prefix \(s\in C^\xi\), \(\xi\le\kappa\), let \(P_s=\{(y,e):y|_\xi=s\}\) and refer to these as prefix fibers.

At \(p=(x,d)\) declare as basic neighborhoods the sets
\[
 N(p,(U_\xi)_{\xi<\kappa})
 =\{p\}\ \cup\!
 \bigcup_{\xi<\kappa}
 \{(y,e):y|_\xi=x|_\xi,\ y_\xi\in U_\xi\setminus\{x_\xi\},\ e\in D\},
 \tag{1}
\]
where \(U_\xi\) is any clopen Cantor neighborhood of \(x_\xi\). Within each displayed piece, the later coordinates are unrestricted. Intersecting two basics at the same center amounts to intersecting their Cantor neighborhoods. If \(q=(y,e)\ne p\) belongs to (1), there is a unique first divergent coordinate \(\xi\). Choose the \(\eta\)-th neighborhood at \(q\) contained in \(U_\eta\) for all \(\eta\le\xi\), and at \(\xi\) disjoint from \(\{x_\xi\}\). Any point in this new basic has first divergence from \(x\) either at some \(\eta<\xi\), with value in \(U_\eta\), or at \(\xi\), with value in \(U_\xi\setminus\{x_\xi\}\). So the new basic is contained in (1), giving the base axioms, also at limit depths. If the sequences of two points differ, either center can exclude the other's value at the first divergent coordinate. If only their \(D\)-labels differ, they never belong to one another's basics. Hence \(X\) is \(T_1\).

Two properties will be used. First, suppose \(|s|=\xi<\kappa\) and \(K\subset C\) is clopen and nonempty. If an open set \(O\) meets the slab
\[
 S(s,K)=\{(y,e):y|_\xi=s,\ y_\xi\in K\},
\]
take a basic neighborhood inside \(O\) centered at a point of the intersection. The inside of \(K\cap U_\xi\) contains another coordinate value since Cantor space is perfect. Therefore it contains a nonempty clopen \(K'\subseteq K\cap U_\xi\setminus\{x_\xi\}\). By (1) the entire thinner slab \(S(s,K')\) lies in \(O\cap S(s,K)\). This works for arbitrary open sets in \(X\), not just the designated coordinate queries. Second, any clopen \(E\subset C\) permits the query
\[
 (X\setminus P_s)\ \cup\ S(s,E). \tag{2}
\]
It is open: a point outside \(P_s\) has a first deviation from \(s\) at some \(\eta<\xi\), and can choose its \(\eta\)-th neighborhood to keep that deviation if all earlier coordinates agree. A point in \(S(s,E)\) chooses \(U_\xi\subset E\); earlier deviations leave \(P_s\) and later deviations leave \(y_\xi\) in \(E\).

## The exact game length

**Lower bound.** During block \(\xi<\kappa\) consisting of the \(\omega\) turns \(\omega\cdot\xi+j\), Hider keeps a whole slab for a fixed prefix \(s\) of length \(\xi\). The first slab on entering this block is \(S(s,C)=P_s\). For any open query disjoint from the current slab take the outside answer and retain the slab. Otherwise use the inside answer and the first property to retain a thinner nonempty clopen slab. By compactness of \(C\), at the end of the block there is a coordinate in all these clopens. Extend \(s\) by that coordinate, retaining its entire prefix fiber in the legal standing. At any limit depth the earlier prefixes agree and their union is the new prefix; its fiber is nonempty and contained in every earlier standing because all tails were unrestricted. Thus no play following this strategy can be reduced to a singleton before \(\omega\cdot\kappa\). At exactly \(\omega\cdot\kappa\) a complete fiber of \(2^m\) labels survives. In the last \(m\) turns Hider can always retain at least half the remaining labels, so every shorter game ending at \(\omega\cdot\kappa+r\) with \(r<m\) also fails for Seeker. Every retained finite or full-prefix set consists of actual points, so the play is consistent with a hidden point if that convention is used.

**Upper bound.** The countable coordinate queries (2) from a clopen base determine the next Cantor coordinate in one block of \(\omega\) turns, or leave an empty standing. Proceed recursively over the prefix, taking unions of the determined coordinates at limit depths. After \(\omega\cdot\kappa\) turns, the standing is contained in one terminal fiber. Any subset of its finite labels is the trace of an open set, by taking the union of one basic for each chosen label and using (1). Then \(m\) binary bit queries suffice. These strategies give
\[
 \operatorname{ps}(X)=\omega\cdot\kappa+m.
\]
The case \(\kappa=0\) is just a discrete set of \(2^m\) points. Every countable ordinal has this form by ordinal division by \(\omega\) on the left.

## Source scope

The paper's Theorem 5.1 attaches one costly Cantor identification block to a space of countable \(\pi\)-weight, and Theorem 5.2 obtains the known zero-dimensional Hausdorff values through \(\omega^2\). The proof here uses the shared idea of preserving full fibers, then builds all levels and a final finite fiber at once using (1). It does not take the supremum of finitely iterated disjoint unions at the limit stage, because that loses the final label. The examples are \(T_1\), and the construction makes no Hausdorff assertion for \(\kappa>0\). The exact arXiv v3 Problem 1.2 has only the ambient \(T_0\) requirement. Reviewed v3, the institute's 2025 seminar record, and author/successor/GitHub search results, with no same-scope answer located.
