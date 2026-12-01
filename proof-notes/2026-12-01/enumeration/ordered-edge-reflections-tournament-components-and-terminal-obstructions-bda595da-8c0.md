# Ordered edge reflections, tournament components and terminal obstructions

[Research question card](../../../problems/enumeration/ordered-edge-reflections-tournament-components-and-terminal-obstructions-bda595da-8c0.md)

## Original problem

Find and analyze an appropriate analogue of edge reflection for linearly ordered finite graphs that uses vertices between its endpoints and models true permutation reflections more closely.

Order retained as data; exact lift of left value-swap on embedded inversion graphs. Original admissibility requires the endpoint edge and that every selected interior vertex is adjacent to at least one endpoint.

[Question 8.8, printed page 21, preceded by the ordered-rank paragraph on page 20. Definitions 2.1 and 2.2, §3, and Q8.1 distinguish operation and admissibility.](https://arxiv.org/pdf/2611.33575#page=21)

## Result

This construction answers [Mandrick–Tenner–Vatter, Question 8.8, arXiv:2611.33575v1 p. 21](https://arxiv.org/pdf/2611.33575#page=21) with a concrete interval reflection on every finite linearly ordered graph. It recovers exactly the original permutation operation, characterizes all ordered graphs that can be emptied and all reversible components, and characterizes the terminal configurations of its forward moves. Terminal edge counts can differ quadratically even from a single starting ordered graph.

## Proof and verification

**Scope.** This construction answers [Mandrick–Tenner–Vatter, Question 8.8, arXiv:2611.33575v1 p. 21](https://arxiv.org/pdf/2611.33575#page=21) with a concrete interval reflection on every finite linearly ordered graph. It recovers exactly the original permutation operation, characterizes all ordered graphs that can be emptied and all reversible components, and characterizes the terminal configurations of its forward moves. Terminal edge counts can differ quadratically even from a single starting ordered graph.

## 1. The operation and its invariant

Take a graph \(G\) on named vertices equipped with a linear order \(L\). For distinct \(u<_{L}v\), let \(F_{uv}(L)\) contain the pair \(uv\) and, for every \(w\) strictly between them, the two pairs \(uw,vw\). Define the ordered reflection at \(u,v\) by
\[
 \mathcal R_{uv}(G,L)
   =\bigl(G\mathbin{\triangle}F_{uv}(L),\ (uv)L\bigr),              \tag{1}
\]
where \((uv)L\) exchanges the positions of these two named vertices. Each other named vertex keeps its position. The graph toggle is precisely the authors' Definition 2.1 with their freely chosen set \(X\) specified as the closed order interval. The move is **forward** under their Definition 2.2 if \(uv\) is an edge and every interior \(w\) is adjacent to at least one endpoint. A **backward** move is the inverse of a forward move. Involution of (1) holds since interchanging the same endpoint positions leaves the set of interior vertices unchanged.

If a permutation is given by its list of values, use those values as named vertices and their position order as \(L\). Its inversions give \(G\). Swapping \(u,v\) toggles an edge exactly when their relative position with the other relevant vertex changes, so (1) is the inversion graph together with its updated position order. Thus (1) gives the whole permutation reflection, with the same labels and the changed order, agreeing with their Figure 3. If ordered graphs are standardized to \([n]\) after each move, implement (1) by the interval toggle and then the label transposition \(uv\) to restore rank labels.

Associate a tournament \(T(G,L)\) on the named vertices: relative to \(L\), orient each nonedge forward and each edge backward. The order comparison of a pair reverses under (1) exactly for pairs in \(F_{uv}(L)\). Its edge status reverses for those same pairs. Hence the direction in \(T\) stays unchanged for every pair. For a fixed tournament \(T\) and a fixed order \(L\), the unique \(G\) is the graph of backward arcs of \(T\) in \(L\). This proves an equivariant description, with all orders of a fixed tournament as states and the reflections acting by endpoint transpositions. When rank labels are used, the state set becomes the orders modulo tournament automorphisms.

Suppose \(uv\) is an edge so that \(T\) contains \(v\to u\). An interior \(w\) is nonadjacent to both endpoints exactly when \(u\to w\to v\), which closes a directed triangle. Therefore, for an arbitrary ordered graph, swapping any pair is possible as a forward or backward move precisely when there is no directed triangle on the pair with third vertex in its open order interval. The direction is the one with the endpoint edge before the move. When forward,
\[
 |E(G)|-|E(\mathcal R_{uv} G)|
      =1+2\,|\{w:u<_{L}w<_{L}v,\ wu,wv\in E(G)\}|.                \tag{2}
\]
Here the expression on the right counts the toggled edge \(uv\), both lost edges for each common neighbor, and zero net change for each interior vertex adjacent to just one endpoint. This is the exact ordered instance of the authors' Observation 2.3.

## 2. Components and distances

Every adjacent transposition is available as a forward or backward move. Thus in the state graph using both directions, the named-label components are precisely the fixed tournaments. In the rank-standardized state graph they are precisely the tournament isomorphism classes. Necessity uses invariance of \(T\). For sufficiency, put the named vertices in any desired order by adjacent transpositions and transport through the chosen tournament isomorphism.

For two standardized ordered graphs \(G,H\) on \([n]\), write \(\operatorname{Iso}(T_G,T_H)\) for the tournament isomorphisms represented as bijections of \([n]\). If every reflection (1) is usable, independent of forward or backward admissibility, the exact distance is
\[
 d_{\rm free}(G,H)
       =\min_{\phi\in\operatorname{Iso}(T_G,T_H)}
                      \bigl(n-c(\phi)\bigr).                     \tag{3}
\]
An empty set of isomorphisms means infinite distance. Every sequence of swaps labels an isomorphism with the final tournament, and at least \(n-c(\phi)\) transpositions are needed. Conversely any isomorphism supplies a target order of the original names and can be realized in that many arbitrary transpositions by splitting cycles. For the distance \(d_{\pm}\) using only forward moves and their inverses one has
\[
 d_{\rm free}(G,H)\le d_\pm(G,H)
       \le \min_{\phi\in\operatorname{Iso}(T_G,T_H)}\operatorname{inv}(\phi).
                                                                    \tag{4}
\]
The upper bound uses adjacent transpositions.

These two distances can differ even on four vertices. Write \(ij\) for the unordered pair \(\{i,j\}\). Take \(G=\{14\}\) and \(H=\{12,13,24,34\}\). The reflection on \(1,4\) maps \(G\) to \(H\), so the free distance is one. It is unavailable in either admissible direction because its endpoints and vertex \(2\) form an interior directed triangle. Direct use of (1) on the other five endpoint pairs gives
\[
 \{12,24\},\quad
 \{12,13,23,34\},\quad
 \{14,23\},\quad
 \{12,23,24,34\},\quad
 \{13,34\},
\]
in endpoint order \(12,13,23,24,34\). Hence no admissible-direction move reaches \(H\) in one step. Every move has odd edge-count change, so any such route has odd length. Endpoints \(13,34,13\) give the length-three route
\[
 \{14\}\ \longrightarrow\ \{12,13,23,34\}\
       \longrightarrow\ \{12,14,24\}\
       \longrightarrow\ \{12,13,24,34\},
\]
where the first and last moves are backwards and the middle move is forward. Thus \(d_\pm=3\).

An ordered graph can be emptied if and only if its tournament is transitive. Necessity follows because the edgeless order has all arcs forward, and therefore has a transitive tournament. For sufficiency, the transitive tournament's unique all-forward order gives each vertex a rank, and the list of those ranks in the initial order is a permutation \(\pi\) whose inversion set is \(G\). As there are no directed triangles, every inverted pair is an admissible forward choice. A nontrivial cycle of \(\pi\), restricted to its own support, has an inversion. Swapping the values in those two positions splits that cycle, increasing the number of cycles by one. Repeating gives exactly \(n-c(\pi)\) forward moves to the empty graph, with a matching lower bound because any transposition changes the cycle count by one. The forward, reversible-admissible and free distances to the empty graph therefore coincide whenever finite. This recovers the source's permutation-reflection bound and makes its exact class of applicability intrinsic to the ordered graph.

## 3. Terminal graphs and a quadratic spread

Call a graph terminal if no forward reflection is possible. Define a DAG \(D\) on the same ordered vertices by giving each nonedge its forward direction. By the triangle predicate in §1, a graph is terminal exactly when every \(u<_{L}v\) either gives an arc \(u\to v\) in \(D\) or has a two-arc path \(u\to w\to v\) in \(D\). Thus the terminal graphs are exactly the complements of the 2-transitive-closure spanners of the directed line. In particular there are terminal, nonempty ordered graphs, and the maximum terminal edge count equals
\[
 \binom n2-S_2(\text{directed line on }n)
     =\binom n2-\Theta(n\log n).                                  \tag{5}
\]
The asymptotic spanner result is established in [Bhattacharyya–Grigorescu–Jha–Jung–Raskhodnikova–Woodruff, Lemma 1.10](https://cs-people.bu.edu/sofya/pubs/spanners-of-grids-full.pdf#page=5). A short check for (5) is to link a median from every smaller vertex and to every larger vertex, then recurse inside the two halves. For the bound in the other direction, split a consecutive interval into two halves. If a vertex of the left half has no outgoing crossing arc and one of the right half has no incoming crossing arc, the first cannot reach the second within two steps. Thus every left vertex has an outgoing crossing arc, or every right vertex has an incoming crossing arc. At least the smaller half's size in arcs is needed at each internal cut of a dyadic subdivision, and arcs of different cuts are distinct. A power-of-two subinterval of length at least \(n/2\) gives the stated order. No new claim on the exact value of the classical spanner parameter is needed.

Even for the same starting state, different forward routes can yield terminal states with different numbers of edges. The starting ordered graph \(G_0=\{12,23,24\}\) gives the following two routes, with the subscripts denoting the transposed positions:
\[
 \begin{split}
 G_0 &\xrightarrow{12} \{13,14\},\\
 G_0 &\xrightarrow{23} \{13,34\}\xrightarrow{34}\{14\}.
 \end{split}                                                       \tag{6}
\]
Each step uses adjacent positions with an edge at that time. In the first terminal graph, vertex \(2\) is an interior common nonneighbor for each edge. It also witnesses terminality in the second.

Expand each named vertex of the starting tournament of (6) into a contiguous block of \(t\) vertices with internal transitive orientation agreeing with the block's order. Between blocks every arc points in the original pair's direction. An admitted base transposition between two distinct blocks lifts to \(t\) ordered transpositions by swapping corresponding ranks within the two blocks. Any intermediate third vertex in one of the two endpoint blocks cannot make a directed triangle because the comparisons from the other block to the two vertices agree. All third vertices from other blocks lie in the interval only if their original block is between the two base blocks, where a forbidden triangle was absent. Thus every individual move in each lifted path is forward and the two endpoint blocks are exchanged with their internal orders preserved. At the resulting states the backward arcs are precisely the complete cross-block pairs from the base terminal graphs. Each has an intermediate common-nonneighbor block provided by the same base witness, so both are terminal. Their edge numbers are \(2t^2\) and \(t^2\). Appending isolated vertices to the right preserves all the forward moves and sink conditions. For every \(n\ge4\) this gives two terminal outputs from a common \(n\)-vertex input with edge-count gap \(\lfloor n/4\rfloor^2\), of the largest possible order.

## 4. Evidence and relationship to earlier models

The source already gives the toggling on inversion graphs, all unordered admissibility rules and the no-shortcut theorem for permutations. The result here pairs the interval toggle with an order update on every ordered graph. Writing edges as backward arcs has earlier uses, including [Damaschke, theory of faulty-comparator sorting, §4 Lemma 3 and Theorem 2](https://doi.org/10.1007/s00224-017-9807-4). That theory uses adjacent transpositions and identifies orders without adjacent backward arcs. Our permitted moves are arbitrary-distance swaps subject to the interior-triangle criterion, so the absence of adjacent backward arcs alone is weaker than our sink condition. The spanner theorem gives its extremal application after the exact terminal equivalence. The explicit same-input quadratic spread and the gap in the two reversible metrics pertain to the ordered reflection in (1).

The companion checker exhaustively tests all 1099 rank-standardized ordered graphs of sizes one through five, every pair transposition, the tournament transport, the triangle criterion, terminality, and forward-emptyability. For every permutation in those sizes it checks the shortest forward path against its true cycle count. It further replays (6) and its block expansion through \(t=12\), as well as the reversible distance-three witness. These tests verify representative finite cases, while (1)–(6) and their proofs give the all-size results.
