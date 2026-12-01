# Exact quasiconvexity of finite-subset spaces and the spacing question

[Research question card](../../../problems/graphs-and-geometry/exact-quasiconvexity-of-finite-subset-spaces-and-the-spacing-question-57005e70-246.md)

## Original problem

Let λ≥1, let X be a λ-quasiconvex metric space, and let n≥3. Equip FS_n(X)={A⊂X: A is finite, nonempty, and |A|≤n} with the Hausdorff distance d_H, and let α_n(λ) be its smallest quasiconvexity constant; the paper establishes max{2,λ}≤α_n(λ)≤2λ. Do there exist z1,z2∈FS_n(X) and a subset D(λ,z1,z2)⊂FS_n(X) such that, for every w∈D(λ,z1,z2), λ d_H(z1,z2)≤max{d_H(z1,w),d_H(w,z2)}—equivalently, such that for every 0<r<λ d_H(z1,z2), the intersection of the two closed d_H-balls of radius r about z1 and z2 with D(λ,z1,z2) is empty—thereby providing the proposed route to α_n(λ)=2λ?

[Section 5](https://arxiv.org/abs/2308.07725)

## Result

For every real $\lambda\ge1$ and integer $n\ge3$, the least universal quasiconvexity guarantee for $FS_n(X)$ over all $\lambda$-quasiconvex metric spaces $X$ is exactly $2\lambda$. In fact the sharp example has base quasiconvexity constant exactly $\lambda$. For $\lambda>1$, no two distinct endpoints in any such space have a $(\lambda,D)$-spaced subset $D$ that every continuous connecting path meets. Thus the constant is sharp even though the proposed ambient spacing route cannot establish its sharpness when $\lambda>1$.

## Proof and verification

**Scope.** For every real $\lambda\ge1$ and integer $n\ge3$, the least universal quasiconvexity guarantee for $FS_n(X)$ over all $\lambda$-quasiconvex metric spaces $X$ is exactly $2\lambda$. In fact the sharp example has base quasiconvexity constant exactly $\lambda$. For $\lambda>1$, no two distinct endpoints in any such space have a $(\lambda,D)$-spaced subset $D$ that every continuous connecting path meets. Thus the constant is sharp even though the proposed ambient spacing route cannot establish its sharpness when $\lambda>1$.

## Original question

Earnest Akofor, “On Quasiconvexity of Precompact-Subset Spaces,” arXiv:2308.07725v5 §5 Question 5.5 and its immediately following spaced-pair question, DOI 10.1007/s41478-024-00827-z. Definition 4.3 gives $(\sigma,D)$-spacing; Corollaries 4.4 and 4.9 connect it to the optimal bound. The result answers the source's universal optimal-constant question and resolves the proposed spacing route using the same all-path budget as the source's midpoint argument. The universal optimal constant is a worst-space guarantee, and a given $\lambda$-quasiconvex space may have better constants.

https://arxiv.org/html/2308.07725v5#S5

The easily missed condition is that a subset used to force path length through ambient distances must actually meet every connecting path, or at least all hypothesized short paths. An arbitrary set as in Definition 4.3 only expresses a geometric distance inequality. Section 3 addresses both meanings.

## 1. Distances compressed at one scale while preserving lengths

For real $\lambda\ge1$ set
\[
f_\lambda(s)=
\begin{cases}
s,&0\le s\le1,\\
1,&1\le s\le\lambda,\\
s/\lambda,&s\ge\lambda .
\end{cases}
\]
This is continuous and nondecreasing and satisfies $s/\lambda\le f_\lambda(s)\le s$. It is subadditive. For $s+t\le1$ all three arguments are on the initial branch. For $1\le s+t\le\lambda$, if either summand is at least $1$ its contribution already equals or exceeds $1$; otherwise the right side equals $s+t$. For $s+t\ge\lambda$ use $f_\lambda(s)+f_\lambda(t)\ge(s+t)/\lambda$. At $\lambda=1$ it is the identity. Therefore $d(x,y)=f_\lambda(|x-y|)$ is a metric on $\mathbb R$.

Write $h_0$ for the usual Euclidean Hausdorff distance on nonempty finite sets and $h$ for the $d$-Hausdorff distance. The finite min-max formula and monotonicity give $h=f_\lambda\circ h_0$. Thus $h$ and $h_0$ agree whenever $h_0\le1$ and define the same topology. Every continuous path in this finite-subset space has equal length in both metrics. Indeed $h\le h_0$ gives one inequality, and every partition can be refined to have each $h_0$-increment at most one by uniform continuity. The sum for the original partition in $h_0$ is then bounded by the $h$-sum of the refinement. This argument also gives equal lengths for continuous paths on the base line.

It follows that $(\mathbb R,d)$ is $\lambda$-quasiconvex by straight paths, and exactly so because the distance between $0$ and $\lambda$ is $1$, whereas every path between them has length at least $\lambda$.

## 2. The bound $2\lambda$ is attained as a guarantee

Fix $n\ge3$. Take two triple groups with centres $c_1=0,c_2=10\lambda$, and $n-3$ pair groups with centres $c_j=10(j-1)\lambda$ for $3\le j\le n-1$. Put
\[
\begin{split}
A&=\{c_1-\lambda,c_1+\lambda,c_2\}\cup\{c_j:3\le j\le n-1\},\\
B&=\{c_1,c_2-\lambda,c_2+\lambda\}\cup\{c_j+\lambda:3\le j\le n-1\}.
\end{split}
\]
The spacing between groups exceeds $2\lambda$. Within each group the opposite endpoint set is at nearest distance $\lambda$ from every point, hence $h_0(A,B)=\lambda$ and $h(A,B)=1$.

If both $h_0(A,W)$ and $h_0(B,W)$ were less than $\lambda$, the two outer points of each triple would require distinct members of $W$ at distance less than $\lambda$. Each pair group also requires at least one member, and no representative works across groups. Thus $W$ would need at least $4+(n-3)=n+1$ members. Every connecting path in $FS_n(\mathbb R)$ consequently has Euclidean Hausdorff length at least $2\lambda$. For a rectifiable path evaluate at a point dividing its arclength into equal halves; the distance to at least one endpoint is $\ge\lambda$ and bounded above by the length of its half. An infinite-length path satisfies the lower bound directly. Section 1 gives the identical lower bound for $h$, where the endpoint distance is only one.

For completeness the matching upper bound follows from the known construction in Akofor Theorem 4.8 and Corollary 4.9, also given explicitly here so it can be used in the spacing argument. For any endpoint sets $A,B$ in any $\lambda$-quasiconvex $X$, let $\delta=d_H(A,B)>0$. In the bipartite graph on disjoint labelled copies of $A,B$ put edges at distances $\le\delta$ and delete edges until the covering of the vertices is inclusion-minimal. Every edge has a degree-one endpoint, so every component is a star (including isolated edges, where either endpoint is the designated centre). Let $Z$ have the physical points at the centres of the stars. For each $a\in A$, join it to the centre of its component by a constant-speed rectifiable path of length at most $\lambda\delta$, allowing stationary paths. Their simultaneous position set moves from $A$ to $Z$, has cardinality at most $|A|$ and Hausdorff Lipschitz constant at most $\lambda\delta$ on $[0,1]$ by matching identical labels at different times. The same construction from $B$ to $Z$, reversed and concatenated, gives a path of length at most $2\lambda\delta$. Repeated physical points from different components do not invalidate the Hausdorff matching or cardinality upper bound. Endpoints at distance zero are joined constantly. This proves $\alpha_n(\lambda)=2\lambda$.

## 3. Why the proposed ambient spacing argument cannot give the bound

Consider the above path $A\to Z$ at time $t\in[0,1]$. For a moving label $a\in A$ and its centre $z\in B$, the current position $u$ satisfies
\[
d(u,a)\le\delta\min(\lambda t,1+\lambda(1-t)),\qquad
d(u,z)\le\delta\min(\lambda(1-t),1+\lambda t)
\]
by the direct subarc bounds and the edge $d(a,z)\le\delta$. Both right sides are at most $M=(\lambda+1)\delta/2$. In a star with centre on the $B$ side there is at least one moving label, counting a stationary zero-length path as such. Thus every $a$ and every $B$-centre in these components has a current representative within $M$, and vice versa. In a star with centre on the $A$ side the centre is stationary and covers all its $B$ leaves within $\delta\le M$, while belonging to $A$ itself. Combining all stars gives
\[
\max(d_H(A,W),d_H(W,B))\le M
\]
for every configuration $W$ of the first stage. Apply the same argument with the labels interchanged to the second stage. Since $(\lambda+1)/2<\lambda$ for $\lambda>1$, the entire connecting path avoids any subset satisfying the source's $(\lambda,D)$ distance inequality. For $\lambda=1$, the $A,B$ of Section 2 form a spaced pair with $D=FS_n(X)$.

If the follow-up asks only for a subset with the stated inequality, without a path requirement, it does exist for every $\lambda\ge1,n\ge3$ even with the same real-line example: choose $D=\{\{r\}\}$ for $r$ at Euclidean distance at least $\lambda^2+\lambda$ from $A\cup B$, so both $d$-Hausdorff distances exceed $\lambda h(A,B)$ for $\lambda>1$ and also exceed it at $\lambda=1$. This literal example is a different matter from separation, while the preceding universal path rules out every such separator. For the lower bound, the relevant separating distances were instead the intrinsic lengths from Section 1 and the Euclidean comparison of Section 2.

## Prior comparison

The source has its uncompressed separated groups in Corollary 4.4 and the complete-relation collapse/expansion upper bound in Theorem 4.8/Corollary 4.9. The earlier Akofor thesis arXiv:2004.09419v4 §§2.1–2.3, particularly Corollary 2.1.15, and arXiv:1811.00603v3 §6 Theorem 6.18, supply the geodesic-source endpoint or the two-sided general estimates. The newer author work on generalized Hausdorff distances arXiv:2503.10815 does not give the quasiconvexity constant. The additional relation here is a subadditive compression preserving the full curve-length structure and achieving the complete endpoint loss, plus the strict distance bound on the author's two-stage path. A search by source question, paper title and spaced/finite-subset metric aliases across the publisher, arXiv, author publication list, MathDB, aiXiv, clawrXiv and GitHub/Lean found no same-range answer.
