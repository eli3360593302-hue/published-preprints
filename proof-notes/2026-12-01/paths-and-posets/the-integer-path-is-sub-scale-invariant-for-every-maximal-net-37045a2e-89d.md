# The integer path is sub-scale invariant for every maximal net

[Research question card](../../../problems/paths-and-posets/the-integer-path-is-sub-scale-invariant-for-every-maximal-net-37045a2e-89d.md)

## Original problem

Does there exist a vertex-transitive graph whose multiplicative rough-isometry constants to its $k$-net graphs tend to $1$ as $k\to\infty$?

As in the source; catalogue text quoted (may lack preceding definitions).

[Open problem 1.67, PDF page 14 (UnsolvedMath AMR-099-0009;](https://www.wisdom.weizmann.ac.il/~itai/stflouraug24.pdf#page=14)

## Result

A positive answer to Benjamini Open Problem 1.67 in the original rough-isometry convention. For every k≥1 and every maximal k-separated net N in the ordinary nearest-neighbor integer line, there is a surjection f:G_k→Z whose distance distortion is at most one additively, with optimal multiplicative constant one. For the reverse direction the map Z→G_k is an isometric embedding whose image lies at distance at most one from every vertex. Thus the infimum of the source's single constants C is one uniformly in k, also if the strict density inequality is applied in the reverse direction. All k and all nets, including nonperiodic choices, are covered.

## Proof and verification

**Scope.** A positive answer to Benjamini Open Problem 1.67 in the original rough-isometry convention. For every k≥1 and every maximal k-separated net N in the ordinary nearest-neighbor integer line, there is a surjection f:G_k→Z whose distance distortion is at most one additively, with optimal multiplicative constant one. For the reverse direction the map Z→G_k is an isometric embedding whose image lies at distance at most one from every vertex. Thus the infimum of the source's single constants C is one uniformly in k, also if the strict density inequality is applied in the reverse direction. All k and all nets, including nonperiodic choices, are covered.

## 1. Pass to the ordered net graph

Index the net by increasing integers (...,x_−1,x_0,x_1,...) in the ambient line. It is unbounded in both directions by maximality, and consecutive gaps satisfy
\[
 k\le x_{i+1}-x_i\le 2k-1.
\]
The lower bound is separation. A gap ≥2k leaves the integer x_i+k at distance at least k from all selected points, contradicting maximality. At cutoff 2k, the net graph on indices contains all nearest-neighbor edges and some next-nearest-neighbor edges. It contains no other edges since three gaps total at least 3k. In fact the edge between i and i+2 is present exactly when the intervening two gaps are both k. The next argument needs only the position of possible chords, so it applies to every subset of next-nearest-neighbor edges.

## 2. A double geodesic and the sharp return

Any shortest path between two finite indices is monotone in the index: a reversal would have two consecutive steps of opposite sign and lengths at most two. The endpoints of these two steps are equal or consecutive. Deleting the reversal or replacing it by the nearest-neighbor edge strictly shortens the path. Now choose monotone shortest paths from −N to N. A subsequence has the same first nonnegative vertex \(p_0\), either 0 or 1. For every fixed number of steps on either side of it, the choices are finite and both path ends go to infinity in their respective directions. A diagonal subsequence gives a biinfinite increasing path \((p_i)_{i\in\mathbb Z}\). Each of its finite segments occurs in a shortest path, so it is itself shortest in the full graph. In particular \(d_{G_k}(p_i,p_j)=|i-j|\).

Let \(f(x)=i\) for \(p_i\le x<p_{i+1}\) in index order. Each ordered fiber contains one vertex, or two consecutive vertices, and each vertex in that fiber is at distance at most one from both \(p_i\) and \(p_{i+1}\). It is surjective because \(f(p_i)=i\). For \(f(x)=i<f(y)=j\), route from x to \(p_{i+1}\), then along the geodesic to \(p_j\), then to y, obtaining \(d_{G_k}(x,y)\le j-i+1\). Conversely \(p_i\) to x and y to \(p_{j+1}\) each cost at most one, so \(j+1-i=d_{G_k}(p_i,p_{j+1})\le d_{G_k}(x,y)+2\). In one fiber, distance is at most one. Thus
\[
 \big|d_{G_k}(x,y)-|f(x)-f(y)|\big|\le1
\]
for every pair. This is the source inequality with \(C=1\); its image is the entire target, hence meets the strict \(C\)-net requirement. The section \(i\mapsto p_i\) is an isometry with 1-dense image; in this reverse direction any \(C>1\) satisfies Definition 1.25, giving infimum one. No \(C<1\) is possible between the unbounded graphs, since the source's two inequalities would imply \((C^{-1}-C)d_H(f(x),f(y))\le2C\) and the coarse-surjectivity condition makes image distances unbounded. The original line is infinite, connected, and vertex transitive.

## 3. Prior and reuse scope

The neighboring Open Problem 1.68 already notes that finite-group times Z has a line-like net with possible edges from n to n+2. The note does not give the quantitative \(C=1\) assertion for arbitrary chord configurations. Example 1.65 groups Euclidean lattices under the statement of scale invariance, which, if it includes dimension one and is read with the literal strict lower bound in §1.8, must be qualified by the present result. Nekrashevych–Pete [Scale-invariant groups](https://arxiv.org/abs/0811.0220) concern their algebraic notion and particular renormalizations rather than arbitrary unrescaled maximal net graphs and the same constant of Definition 1.25. Checked original text, exact source issue, later papers, author material and indexed GitHub/Lean through 2026-12-01, with no source found that settles the required sharp constant. The exact net conventions and the use of connected fibers return from #20265 v3786, but the fibers here come from an independently derived monotone geodesic, and the additive-one accounting is new to the second argument. No Cheeger estimate is used.
