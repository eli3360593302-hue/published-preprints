# Scale-uniform Cheeger bounds fail at (1,10), but grow exponentially on regular trees

[Research question card](../../../problems/paths-and-posets/scale-uniform-cheeger-bounds-fail-at-1-10-but-grow-exponentially-on-regular-trees-41730382-51e.md)

## Original problem

There is a positive function $f(h,d,k)$ such that every graph $G$ with $h(G)>h>0$ and maximum degree less than $d$ has $h(G_k)>f(h,d,k)$ for each $k$-net graph $G_k$. Is $\inf_k f(1,10,k)>0$? In particular, what is the behavior of this bound for $k$-nets in a regular tree?

As in the source; catalogue text quoted (may lack preceding definitions).

[Open problem 1.72, PDF page 15 (UnsolvedMath AMR-099-0012;](https://www.wisdom.weizmann.ac.il/~itai/stflouraug24.pdf#page=15)

## Result

Both clauses of Benjamini, Coarse Geometry and Randomness, Open Problem 1.72. There is one connected countable graph of maximum degree at most 9 and outer-vertex Cheeger constant at least 3/2 that has maximal k-separated net graphs with Cheeger constants tending exponentially to zero. Conversely on every infinite D-regular tree, D≥3, every maximal k-separated net graph has Cheeger constant at least (D−2)|B_T(o,floor((k−1)/2))|, hence grows uniformly exponentially with k. The net uses the exact 2k edge cutoff. We also give an exponential upper bound on regular trees.

## Proof and verification

**Scope.** Both clauses of Benjamini, Coarse Geometry and Randomness, Open Problem 1.72. There is one connected countable graph of maximum degree at most 9 and outer-vertex Cheeger constant at least 3/2 that has maximal k-separated net graphs with Cheeger constants tending exponentially to zero. Conversely on every infinite D-regular tree, D≥3, every maximal k-separated net graph has Cheeger constant at least (D−2)|B_T(o,floor((k−1)/2))|, hence grows uniformly exponentially with k. The net uses the exact 2k edge cutoff. We also give an exponential upper bound on regular trees.

Here \(h(J)=\inf_{S}|\partial_J S|/|S|\) over nonempty finite sets in the infinite graph, with \(\partial_J S\) the outside vertices adjacent to \(S\). A net is maximal by inclusion with mutual distances at least integer k, so its centers cover all vertices at radius k−1. The net graph joins centers at distance ≤2k in the original graph.

## 1. A single-net block

For k≥5 let r=k−3, a=k−1 and M_k=floor(8^r/(5·3^a)). Work with the sufficiently large k for which M_k≥1. Form one complete rooted 8-ary tree of depth r, whose root is y. Each of its 8^r leaves, called a terminal, is the root of its own infinite ternary descendant tree. Separately form M_k complete rooted ternary trees of depth a. Each of their M_k·3^a leaves (ports) is joined to five different terminals by five edges. Choose all these terminal assignments globally injective, possible by the definition of M_k. Treat the graphs as unweighted simple graphs; temporary orientations and weights below are only for counting the boundary.

Orient all tree edges away from the respective roots and all port edges from port to terminal. Give every edge entering a terminal weight 1/2 and every other edge weight 1. The total incoming weight is at most one at every vertex. The outgoing weight is at least 5/2 at every vertex: three for ordinary ternary branching and terminals into their infinite trees, five halves at each port, and at least four at a branching vertex of the 8-ary tree. Thus for any finite S, the total weight leaving S is at least (5/2−1)|S|, because internal outgoing edges use at most the total weight entering S. Each vertex of the outer boundary receives at most one unit from S. Therefore h≥3/2, while the maximum degree is at most 9 (internal 8-ary vertices have at most one parent and eight children).

Prescribe all M_k ternary roots, and y, as net centers. Two different ternary roots are at least 2k apart: any path between them must travel k−1 steps in each gadget to its port, then use a port-to-terminal edge for each. From each root to y the distance is at least k and at most k+r=2k−3, the upper bound by choosing any of its ports. Thus y and all the ternary roots can coexist in a k-separated set, and y is adjacent to each of them in the net graph.

For each infinite exterior tree with terminal root, prescribe some additional centers at relative depth L=k+2. More precisely, put u=L−floor((k−1)/2) and choose one depth-L descendant of every vertex at relative depth u. The selected centers at one terminal have mutual distance at least 2(L−u+1)≥k, since their last common ancestor is at depth at most u−1. Centers at different terminals are at least 2L apart as each must first exit its own descendant tree. Distance to y is at least L and distance to any gadget root is ≥k+L, as every path from a gadget root to an exterior tree exits that gadget to some terminal first. The prescribed set is therefore k-separated.

It already covers at radius k−1 the entire 8-ary connector tree, all gadgets, and the first L levels of each infinite tree. The connector and levels 0,1,2 from a terminal are covered by y, since r+2=k−1. Each inner gadget is covered by its own root. For exterior levels 3 through u, a chosen descendant at depth L is within L−3=k−1 (every vertex of depth <u has a depth-u descendant). For levels u through L, the selected center at depth L in the same depth-u subtree is at distance at most 2(L−u)≤k−1. Among the prescribed outside centers only y can be within 2k of any gadget root. Any vertex left available for a maximal extension is deeper than L in an exterior tree, hence has distance >2k from every gadget root as well. Extending the set to a maximal k-separated set, for instance greedily along an enumeration, therefore gives for the set of the M_k gadget roots an outer net boundary of exactly {y}, and h(G_k)≤1/M_k. The count M_k grows exponentially like (8/3)^k up to a fixed factor.

## 2. The same ambient graph for all k

Use one copy of the preceding countable block for every sufficiently large integer k. Link successive blocks by a single bridge between vertices at relative depth at least L+1 in their respective exterior trees. Such endpoints have native degree four and may be chosen distinct within each block. Adding these edges cannot remove any old outer-boundary vertex of any finite set, so the bound h≥3/2 holds on the connected union, by summing the disjoint-block inequalities. Maximum degree remains at most 9. The block quotient is a path, so bridges provide no shortcuts for two vertices in the same block. Every path from a gadget center of block k to another block must reach a deep bridge endpoint and has length >2k. Hence the net prescription in block k can be extended greedily to the whole graph with exactly the same one-vertex net boundary for its M_k gadget centers. This is one ambient graph of strict h>1 and degree<10, so no positive infimum of the universal lower bounds can hold.

## 3. Every regular tree has the opposite behavior

In the infinite D-regular tree T, let N be any maximal k-separated set. Assign each vertex to a nearest center, breaking ties using a fixed enumeration of centers. Each Voronoi cell is a connected subtree. Indeed if z is assigned to s and x is on the geodesic from z to s, for any competing t,
\[
 d(x,t)-d(x,s)\ge d(z,t)-d(z,s).
\]
Thus s still wins strictly over each strictly farther competitor, and the global tie order is unchanged for any remaining ties. The cell lies in the finite ball of radius k−1 about s and contains its entire radius j=floor((k−1)/2) ball, since other centers are at distance ≥k.

Contract these cells in T. The quotient is a simple tree, since two cross edges between the same cells or a quotient cycle would create a cycle in T along the connected cells. Each quotient adjacency is an edge of the net graph because its centers have distance at most 2(k−1)+1, using the crossing tree edge. A cell of size b has exactly Db−2(b−1)=(D−2)b+2 crossing edges, counted from its vertices. Thus the quotient minimum degree is at least \(\delta=(D−2)|B_T(o,j)|+2\). Orient its edges toward a fixed end (it is an infinite locally finite tree). Every vertex has ≥δ−1 children, and different vertices have disjoint sets of children. For a finite S, at least (δ−2)|S| of these children lie outside S, yielding the stated lower bound in the quotient and hence in the net graph. For the upper bound, test the singleton of any center; its degree is at most |B_T(o,2k)|−1. For each fixed D≥3 this sandwiches the bounds between exponential functions of k uniformly over all choices of the maximal net.

## 4. Source boundary

The motivating Benjamini/Schramm Example 1.70 uses a degree that grows with the instance; Example 1.71 specifies a degree-bounded tree-to-tree connector but does not meet the strict h>1 threshold. In fact the vertex set of its whole finite 8-ary attached tree has outer boundary exactly its leaf count, divided by more than that many vertices. The book proceeds to pose this strict (1,10) question and the regular-tree clause. Our gadget explicitly pays strict expansion and both cutoff inequalities. The classical Benjamini–Schramm theorem [Every Graph with a Positive Cheeger Constant Contains a Tree with a Positive Cheeger Constant](https://weizmann.elsevierpure.com/en/publications/every-graph-with-a-positive-cheeger-constant-contains-a-tree-with/) yields a spanning forest in the input graph at an integer expansion threshold. It does not provide the multiplicity-one connected quotient used here and cannot be applied to infer the regular-tree behavior for a general ambient graph. Checked the exact original, author/book/publication surfaces, subsequent papers on expansion and nets, indexed GitHub/Lean and source key AMR-099-0012 through 2026-12-01. No same-range quantitative positive tree result combined with a counterexample at the strict fixed general threshold was located.
