# Idempotent cones do not imply interpolation of the reconstructed relation

[Research question card](../../../problems/open-systems/idempotent-cones-do-not-imply-interpolation-of-the-reconstructed-relation-88dc18e0-c60.md)

## Original problem

For an arbitrary locale P and a parallel arbitrary-join-preserving cone pair (u,d) on ΩP, is its reconstructed fixed-point relation R_{u,d} interpolative (R_{u,d}⊆R_{u,d}∘R_{u,d}) if u≤u∘u and d≤d∘d? Necessity is known. The equality of the square with R_{u²,d²} is a separate sufficient mechanism for that implication.

The same conic frame maps and frame quotient as in original Remark 10.12; no assumption that u,d are inflationary or that R is reflexive

[Remark 10.12, opening sentence on the analogous characterization of interpolation; Proposition 10.9 states necessary inequalities](https://arxiv.org/pdf/2605.04038v2#page=40)

## Result

There is a four-point finite locale with parallel arbitrary-join-preserving cones satisfying $u^2=u$ and $d^2=d$, whose actual reconstructed fixed-point localic relation is transitive but fails the source's interpolation condition $R\subseteq R\circ R$. In particular the two inequalities are insufficient.

## Proof and verification

Negative answer to the interpolation-characterization question at the start of Nesta van der Schaaf, [arXiv:2605.04038v2, Remark 10.12, printed p. 40](https://arxiv.org/pdf/2605.04038v2#page=40). Proposition 10.9 gives necessity of the two inequalities. The stronger square reconstruction question from the same remark is

**Scope.** There is a four-point finite locale with parallel arbitrary-join-preserving cones satisfying $u^2=u$ and $d^2=d$, whose actual reconstructed fixed-point localic relation is transitive but fails the source's interpolation condition $R\subseteq R\circ R$. In particular the two inequalities are insufficient.

## Finite formula and original relation

For a finite poset $P$ with opens its upsets, let $T\subseteq P^2$ be a relation with open coordinate projections. Its conic maps $u_T,d_T$ are respectively direct and inverse relational images of upsets and preserve joins. They are parallel since one and the same pair witnessing either reduced cone inequality witnesses the other coordinate's membership. The reconstruction formula proved in #23702 is
$$
 R_{u_T,d_T}
 =T^\sharp:=\{(x,y): y\in u_T(\uparrow x),\ x\in d_T(\uparrow y)\}.
\tag{1}
$$
For completeness, these two tests are necessary for any open-cone relation with cones below $u_T,d_T$. In $T^\sharp$ they come from pairs $(a,y),(x,b)\in T$ with $a\ge x,b\ge y$. They imply that enlarging an upset in either coordinate yields exactly the same projected images as for $T$. They also give the two openness liftings: to lift the first coordinate $x$ use $(x,b)$ with the open source of $T$; to lift the second use $(a,y)$ with the open target. Therefore $T^\sharp$ is the maximum open-cone relation with these cones, the defining universal property of the quotient reconstruction by the source's Corollary 8.5. The finite locale and its sublocales are represented by their finite posets of points. In particular the localic pullback and image defining composition recover the usual relational product, and every subset represented in these formulas has its induced order.

Let $P$ consist of two incomparable chains $a<A$ and $b<B$. Introduce the relation
$$
 T=(\{a,A\}\times\{b,B\})\ \cup\ \{(A,A),(B,B)\}.
\tag{2}
$$
The full rectangle permits increasing either coordinate whenever needed, and the two loops are at maximal points. Thus the coordinate maps are open. The cone values on principal upsets, hence on all opens after taking joins, are
$$
\begin{array}{c|cc}
 V&u_T(V)&d_T(V)\\ \hline
 \uparrow a &\{A,b,B\}&\{A\}\\
 \uparrow A &\{A,b,B\}&\{A\}\\
 \uparrow b &\{B\}&\{a,A,B\}\\
 \uparrow B &\{B\}&\{a,A,B\}.
\end{array}
$$
For a source $a$ or $A$, the first criterion of (1) permits $A,b,B$ as targets. The target $A$ passes the second criterion only for the source $A$, while $b,B$ both pass for either source. For sources $b$ or $B$, only the target $B$ passes the first criterion, and its second criterion admits $B$ but not $b$. Thus (1) returns exactly (2).

## Cone inequalities and actual missing interpolation

The two possible nonempty values of $u_T$ on principal upsets are each fixed by $u_T$. The value $\{A,b,B\}$ includes the source $A$, whose images already cover it, and no outgoing edge from $b,B$ leaves that set. The value $\{B\}$ is fixed by the loop at $B$. For $d_T$, the value $\{a,A,B\}$ includes target $B$, whose preimage already covers it, and the only additional incoming edge to $a,A$ is the loop at $A$. The value $\{A\}$ is fixed by the loop at $A$. Hence $u_T^2=u_T$ and $d_T^2=d_T$ on principal upsets and, by join preservation, on all opens.

Nevertheless $T^2=T\setminus\{(a,b)\}$. Every other edge uses a loop at one endpoint as a two-step witness. The only possible intermediate vertices out of $a$ are $b$ and $B$, and neither has an edge to $b$. No new edge arises because (2) is transitive: from the first chain one may step within its top singleton or into the second chain, while within the second chain the only outgoing edge is the loop at $B$. Thus the fixed-point relation has a genuine present edge that fails interpolation even at identical squared cones.

Reuse and scope. The reusable step from #23702 is (1), which replaces a fresh frame-quotient or frame-congruence calculation by two principal-upset tests. The witness here is a different relation, designed so both cone inequalities hold identically. The missing pair in #23702 was absent from its original relation, and that example fails $u\le u^2$, so it could not answer the interpolation question. The earlier source Counterexample 10.10 also lacks the reconstructed fixed-point guarantee. The same primary v2 still states the interpolation question as open, and the cited [point-free spacetime thesis](https://arxiv.org/abs/2406.15406) and exact source/author searches did not supply this criterion counterexample.
