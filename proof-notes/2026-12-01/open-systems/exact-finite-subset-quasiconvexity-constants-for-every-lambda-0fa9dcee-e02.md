# Exact finite-subset quasiconvexity constants for every $\lambda$

[Research question card](../../../problems/open-systems/exact-finite-subset-quasiconvexity-constants-for-every-lambda-0fa9dcee-e02.md)

## Original problem

Let lambda >= 1, let X be a lambda-quasiconvex metric space (that is, every two points of X can be joined by a path of length at most lambda times their distance), and let FS_n(X) be the space of nonempty finite subsets of X of cardinality at most n, with the Hausdorff metric. If alpha_n(lambda) denotes the least quasiconvexity constant of FS_n(X), then alpha_1(lambda)=alpha_2(lambda)=lambda and, for every integer n >= 3, max(2,lambda) <= alpha_n(lambda) <= 2lambda. What is alpha_n(lambda) for every n >= 3; in particular, is alpha_n(lambda)=2lambda for every n >= 3?

[Section 5](https://arxiv.org/abs/2308.07725)

## Result

For every real $\lambda\ge1$, $\alpha_1(\lambda)=\alpha_2(\lambda)=\lambda$ and $\alpha_n(\lambda)=2\lambda$ for every integer $n\ge3$. For each $\lambda$ one metric on the real line attains all these constants, including a specified pair attaining the factor $2\lambda$ for each $n\ge3$.

## Proof and verification

Earnest Akofor, [*On Quasiconvexity of Precompact-Subset Spaces*, arXiv:2308.07725v5, Corollary 4.9 and Question 5.5](https://arxiv.org/pdf/2308.07725v5#page=16), DOI [10.1007/s41478-024-00827-z](https://doi.org/10.1007/s41478-024-00827-z). The question asks for the best universal constant of the finite-subset construction on \(\lambda\)-quasiconvex metric spaces.

**Scope.** For every real \(\lambda\ge1\), \(\alpha_1(\lambda)=\alpha_2(\lambda)=\lambda\) and \(\alpha_n(\lambda)=2\lambda\) for every integer \(n\ge3\). For each \(\lambda\) one metric on the real line attains all these constants, including a specified pair attaining the factor \(2\lambda\) for each \(n\ge3\).

## A metric whose point distances contract by exactly \(\lambda\) at unit steps

On \(X=\mathbb R\) put
\[
d_\lambda(x,y)=\inf_{k\in\mathbb Z}\left(|y-x-k|+\frac{|k|}{\lambda}\right).
\]
Symmetry uses \(k\mapsto-k\) and triangle uses \(k+\ell\) as a competitor for the composed displacement. The bounds \(|y-x|/\lambda\le d_\lambda(x,y)\le|y-x|\) follow from the triangle inequality on the line and the zero competitor. In particular this defines a metric with the Euclidean topology. If \(|y-x|\le1/\lambda\), any nonzero integer competitor costs at least \(1/\lambda\), so \(d_\lambda(x,y)=|y-x|\) there. The integer \(k=1\) also gives \(d_\lambda(x,x+1)=1/\lambda\).

Let \(h_0,h_\lambda\) be the Hausdorff metrics from the Euclidean and new point metrics on \(FS_n(\mathbb R)\). Then \(h_0/\lambda\le h_\lambda\le h_0\). If \(h_0(A,B)\le1/\lambda\), the point-to-set minimum for \(a\in A\) in either metric is the same: a Euclidean minimizer is within the common local radius, and any point beyond it has \(d_\lambda\) at least \(1/\lambda\) since either \(k=0\) or \(k\ne0\) costs that much. Repeat from \(B\) to \(A\). Thus the two Hausdorff metrics coincide for \(h_0(A,B)\le1/\lambda\). A continuous curve in \(X\) or \(FS_n(X)\) has equal lengths in the two metrics. Refine any partition until successive values in the Euclidean metric are within the common radius (uniform continuity on the compact time interval); refinement never decreases a partition sum. The global upper and local equality then give both length inequalities, also for infinite length.

Euclidean line segments have \(d_\lambda\)-length \(|y-x|\le\lambda d_\lambda(x,y)\), so \(X\) is \(\lambda\)-quasiconvex. Any curve joining \(x\) to \(x+1\) has length at least \(1\), so its optimal constant is exactly \(\lambda\).

## Exact hyperspace obstruction

For \(n\ge3\) pick \(n-3\) sentinels \(S=\{20,30,\ldots,10(n-2)\}\) (empty when \(n=3\)) and set
\[
A=\{0,2,11\}\cup S,\qquad B=\{1,10,12\}\cup S.
\]
The Euclidean Hausdorff distance is \(1\). Each endpoint has a match across the sets either at displacement \(1\) or at zero. Together with \(h_\lambda\ge h_0/\lambda\), this proves \(h_\lambda(A,B)=1/\lambda\).

Any Euclidean Hausdorff path of length \(L<2\) from \(A\) to \(B\) would contain a point set \(C\) with \(h_0(A,C),h_0(C,B)\le L/2<1\), by splitting its rectifiable length in half. Then \(C\) must intersect each open radius-one Euclidean interval centered at \(0,2,10,12\), and at every sentinel. These \(n+1\) intervals are disjoint, contradicting \(|C|\le n\). The equality of curve lengths gives the same obstruction in \(h_\lambda\). A path of length \(2\) exists: first move \(0\) and \(2\) to \(1\) over one unit of time holding \(11\) and the sentinels fixed, then split \(11\) simultaneously to \(10\) and \(12\) over one unit of time while holding \(1\) and the sentinels fixed. Each phase is Euclidean Hausdorff 1-Lipschitz and the cardinality is at most \(n\) throughout. The length-to-distance ratio is exactly \(2\lambda\).

## Universal upper bounds

Corollary 4.9 gives the matching upper bound \(2\lambda\). A direct construction also follows from the finite endpoint relation used by the source. For endpoints \(A,B\) of Hausdorff distance \(h>0\), choose an inclusion-minimal bipartite edge cover in the relation \(d(a,b)\le h\) (separate copies of the sets are used). Every edge has an endpoint of degree one, because otherwise that single edge could be deleted. Thus each component is either a star or an isolated edge. In a star with center on the \(B\)-side, move all \(A\)-leaves to the center in phase one, then hold that center in phase two. For a center on the \(A\)-side, hold that center in phase one and move it simultaneously along the branches to its \(B\)-leaves in phase two. An isolated edge may be assigned to either phase. Branch trajectories have length at most \(\lambda h\) by the base hypothesis; parameterize each proportionally to arclength on the common phase interval. In phase one the set follows at most \(|A|\) paths, and in phase two at most \(|B|\). Their image-set path has Hausdorff Lipschitz constant at most \(\lambda h\) on each unit phase interval, hence total length at most \(2\lambda h\). The point of joining the two phases consists of the centers of the components, exactly the same from each side.

For \(n=2\), one may instead choose such a cover with at most two edges: if both sides have size two and all vertices have a neighbor, the two-element Hall condition is automatic, while if a side is a singleton the cover has at most two edges directly. Use all the resulting branches in one phase. The singleton pair \(\{0\},\{1\}\) in the metric constructed here forces length at least \(1\) against distance \(1/\lambda\) in both \(FS_1\) and \(FS_2\). The zero Hausdorff-distance case is the constant curve.

## Prior scope

The source's earlier Corollary 4.4 and Akofor's [arXiv:1811.00603v3, §6](https://arxiv.org/pdf/1811.00603v3) already use a spaced Euclidean configuration at \(\lambda=1\), and this case is retained here. Corollary 4.9 gives \(2\lambda\) upstairs but only \(\max(2,\lambda)\) below. The step giving the full constant is the explicit base metric with compressed endpoint distances, unchanged Hausdorff curve lengths, and an exact ratio witnessed by finite sets. The last sentence of Question 5.5 additionally asks about a particular proposed spaced-pair method (in terms of an auxiliary \(D\)); the numerical question is resolved directly by the intrinsic curve obstruction. Targeted searches of the source and publication records, the author thesis and attributed followup work, exact terms, GitHub and Lean found no same-scope determination of the \(\lambda>1\) constant.
