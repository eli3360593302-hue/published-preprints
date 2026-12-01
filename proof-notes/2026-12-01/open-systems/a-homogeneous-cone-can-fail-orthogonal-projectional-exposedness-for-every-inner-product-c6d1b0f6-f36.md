# A homogeneous cone can fail orthogonal projectional exposedness for every inner product

[Research question card](../../../problems/open-systems/a-homogeneous-cone-can-fail-orthogonal-projectional-exposedness-for-every-inner-product-c6d1b0f6-f36.md)

## Original problem

Does every finite-dimensional homogeneous closed cone K admit one positive definite inner product on span(K) for which the orthogonal projection onto span(F) maps K onto F for every face F of K? A related concrete question after Proposition 4.6 is whether changing the inner product permits any non-disjoint-union-of-cliques homogeneous chordal graph PSD-completion cone to have this property.

All finite-dimensional homogeneous closed cones, or equivalently closures of open regular homogeneous cones after passing to the span and taking a pointed example. Same single positive definite inner product for all faces; exact map F as image

[§5(b), first interrogative immediately before the symmetric-only characterization; concrete open observation immediately following Proposition 4.6](https://arxiv.org/html/2501.09581v2#S5)

## Result

Neither the five-dimensional sparse positive-semidefinite cone on the three-vertex path nor its positive-semidefinite completion dual is orthogonally projectionally exposed for any inner product. For any finite graph, its sparse and its completion cone each have a successful inner product if and only if the graph is a disjoint union of cliques. This answers the original universal existence question and the chordal completion remark. The general characterization of all homogeneous cones that admit such an inner product is a different question.

## Proof and verification

Negative answer to the first question in Gouveia, Ito and Lourenço, [arXiv:2501.09581v3 §5(b)](https://arxiv.org/html/2501.09581v3#S5), also in [v2 §5(b)](https://arxiv.org/html/2501.09581v2#S5). The precise graph-level gap follows Proposition 4.6 in v3 and Proposition 4.5 in v2.

**Scope.** Neither the five-dimensional sparse positive-semidefinite cone on the three-vertex path nor its positive-semidefinite completion dual is orthogonally projectionally exposed for any inner product. For any finite graph, its sparse and its completion cone each have a successful inner product if and only if the graph is a disjoint union of cliques. This answers the original universal existence question and the chordal completion remark. The general characterization of all homogeneous cones that admit such an inner product is a different question.

## Limiting projections and a necessary condition

Let $K$ span a finite-dimensional real vector space $E$. If an idempotent linear map $P$ satisfies $P(K)=F$, its range is exactly $\operatorname{span}F$ by spanning. If $P$ is self-adjoint for a fixed inner product, it is consequently the unique orthogonal projector onto this span.

Suppose faces $F_j$ have spans $L_j$ of dimension $d$, and bases of $L_j$ converge to $d$ independent vectors spanning $L$. For any fixed positive definite inner product the orthogonal projectors $P_j$ onto $L_j$ converge to the orthogonal projector $P$ onto $L$. Indeed, if $B_j$ holds the basis columns and $G$ is the metric matrix, the formula is $B_j(B_j^\top G B_j)^{-1}B_j^\top G$, with invertible limiting Gram matrix. If every finite limit of a sequence $x_j\in F_j$ belongs to a fixed subspace $L'$ of dimension less than $d$, no common inner product exposes all these faces. Otherwise $P_j x\in F_j$ for every $x\in K$, implying $P(K)\subseteq L'$. As $K$ spans $E$, this would force the entire range $L$ into $L'$, contradicting their dimensions.

## The homogeneous completion cone

Label the middle vertex of the path by $3$. In the ambient patterned space with matrix
$$
 X(a,b,c,x,y)=
 \begin{bmatrix}a&0&x\\0&b&y\\x&y&c\end{bmatrix}
$$
the completion cone $C$ consists of those coordinates admitting some real entry in place of each symmetric zero. It is exactly
$$
 C=\{(a,b,c,x,y):a,b,c\ge0,\ ac\ge x^2,\ bc\ge y^2\}.
\tag{1}
$$
The conditions are necessary by principal minors. If $c>0$, the missing entry $xy/c$ gives a positive semidefinite completion by the Schur complement. At $c=0$ the two given off-diagonals vanish and a diagonal completion is available. The cone spans $E$ since (1) has interior.

For $u>0$, the inequality $a-2ux+u^2c\ge0$ holds since the first edge block is positive semidefinite. Its zero face $F_u$ has $a=u^2c$ and $x=uc$: the quadratic form of the first edge block vanishes on $(1,-u)$, so that vector is in the block's kernel. Conversely these two equalities imply zero. The remaining condition $b,c\ge0,bc\ge y^2$ has interior in variables $(b,c,y)$, so $F_u$ has three-dimensional span. In coordinate vectors its span has basis
$$
 e_a+u^{-1}e_x+u^{-2}e_c,\qquad e_b,\qquad e_y.
$$
As $u\to\infty$, this basis tends to $e_a,e_b,e_y$, still three independent vectors. In any bounded sequence drawn from these faces, $c=a/u^2\to0$, $x=a/u\to0$, and $|y|^2\le bc\to0$. Every finite limit lies in the two-dimensional space $\operatorname{span}\{e_a,e_b\}$. The necessary condition above therefore rules out every inner product.

For homogeneity, the sparse cone $K=\{X(a,b,c,x,y)\succeq0\}$ is homogeneous. Its positive definite members have a Cholesky factor of the form
$$
 T=\begin{bmatrix}t_1&0&0\\0&t_2&0\\u&v&t_3\end{bmatrix},\qquad t_i>0 .
$$
Such matrices and their inverses preserve the zero pattern by congruence. Thus these congruences act transitively on the interior. For the trace inner product, $C=K^*$: by (1) it is the closed image of the full PSD cone under orthogonal projection onto the patterned space, and the dual of that image is the PSD cone intersected with the patterned space. As the dual of a homogeneous proper cone is homogeneous (the standard duality of homogeneous cones, used in the source's §3.4), $C$ is a homogeneous counterexample. The separate sparse-cone proof below also supplies a counterexample directly from the explicit congruence action.

## The homogeneous sparse cone

Let $r_1(u)=(1,0,u)^\top$, $r_2(u)=(0,1,u)^\top$, and $R_i(u)=r_i(u)r_i(u)^\top$. Consider the face of $K$ where the matrix range lies in $W_u=\operatorname{span}\{r_1(u),r_2(u)\}$. It is exposed by the trace pairing with the ordinary Euclidean projector onto $W_u^\perp$. With $D_u$ the three-by-two matrix with these column vectors, the PSD matrices supported on $W_u$ are exactly $D_u M D_u^\top$ for $M\succeq0$. The sparse constraint is $M_{12}=0$, so the face is exactly the nonnegative cone generated by $R_1(u),R_2(u)$.

Its span has basis $R_1(u)/u^2$ and $(R_1(u)-R_2(u))/u$, which in patterned coordinates tends to $e_c$ and $e_x-e_y$, still independent. For every bounded sequence $\alpha_u R_1(u)+\beta_u R_2(u)$ in the faces, the nonnegative coefficients obey $(\alpha_u+\beta_u)u^2=O(1)$ by the bottom-right coordinate. Thus the first two diagonal entries and both off-diagonal entries converge to zero. The bounded face limits lie in $\operatorname{span}\{e_c\}$. The same rank contradiction rules out every inner product on $K$.

## Induced paths and all graph cones

The common-inner-product property is inherited by faces: all subfaces of a face are faces of the original cone, and restricting the orthogonal projector to $\operatorname{span}F$ gives the projector for the restricted metric. Positivity follows by restriction, and every point of the subface is fixed. For either graph cone, setting the sum of diagonals outside a vertex subset $U$ to zero exposes a face linearly isomorphic to the same cone for the induced graph on $U$. For sparse PSD matrices a zero diagonal forces the whole associated row and column to vanish. For completions the same argument holds in any PSD completion, and conversely any completion on $U$ extends by zeros.

A graph with a component that is not a clique has an induced three-vertex path, obtained from the first three vertices of a shortest path between two nonadjacent vertices in that component. The inherited-face test and the two obstructions above rule out any common metric. Conversely, for a disjoint union of cliques, each graph cone is a block product of full PSD cones, so the trace product metric works by the usual PSD face compressions, as in the source's Proposition 4.6.

Prior check. Both original versions leave universal existence and the changed-metric graph possibility open. Proposition 4.6 in v3 concerns the trace metric specifically; this proof applies simultaneously to an arbitrary positive definite metric. Gouveia and Lourenço, [*Self-dual polyhedral cones and their slack matrices*](https://doi.org/10.1137/22M1519869), discusses self-duality and orthogonal projectors in related settings. [*Carathéodory number of homogeneous convex cones*](https://arxiv.org/html/2511.17051) uses particular orthogonal projections onto principal faces for Carathéodory numbers; it does not analyze a common metric along the collapsing face spans. Targeted exact-source and successor searches did not locate a prior arbitrary-inner-product path obstruction.
