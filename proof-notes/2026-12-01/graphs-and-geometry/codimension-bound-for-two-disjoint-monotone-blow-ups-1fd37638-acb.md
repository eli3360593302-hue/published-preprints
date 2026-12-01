# Codimension bound for two disjoint monotone blow-ups

[Research question card](../../../problems/graphs-and-geometry/codimension-bound-for-two-disjoint-monotone-blow-ups-1fd37638-acb.md)

## Original problem

For an integer n >= 2, does there exist a monotone n-polytope P—that is, a smooth reflexive lattice polytope—having two disjoint faces F_1 and F_2 of codimensions k_1,k_2 >= 2 such that the blow-up of P at each F_i is again a monotone polytope and k_1+k_2 > n+2? Equivalently in the paper's terminology, can a monotone n-polytope admit two disjoint monotone blow-ups whose codimensions add to more than n+2, despite the fact that for the monotone simplex (n+1)Delta_n two disjoint monotone blow-ups occur only when the codimensions add to n+1 or n+2?

[Section 5, Concluding remarks and a question](https://arxiv.org/abs/2308.03085v1)

## Result

For every smooth reflexive lattice $n$-polytope, any two disjoint monotone blow-ups have codimensions $k_1,k_2$ with $k_1+k_2\le n+2$. The argument treats arbitrary dimensions and their actual disjoint truncations. Equality is attained, for example, by the two opposite codimension-three edges in the monotone $4$-simplex as covered by Pelayo–Santos Theorem 1.4. In the opposite-normal case the two original defining sets of facet normals are disjoint.

## Proof and verification

**Scope.** For every smooth reflexive lattice $n$-polytope, any two disjoint monotone blow-ups have codimensions $k_1,k_2$ with $k_1+k_2\le n+2$. The argument treats arbitrary dimensions and their actual disjoint truncations. Equality is attained, for example, by the two opposite codimension-three edges in the monotone $4$-simplex as covered by Pelayo–Santos Theorem 1.4. In the opposite-normal case the two original defining sets of facet normals are disjoint.

## Original printed question and conventions

Álvaro Pelayo and Francisco Santos, “The structure of monotone blow-ups in symplectic toric geometry and a question of McDuff,” *Annali della Scuola Normale Superiore di Pisa – Classe di Scienze*, DOI 10.2422/2036-2145.202309_015, published p.13, Question 5.1. The published question asks whether there is a monotone $n$-polytope with two *disjoint monotone blow-ups* whose codimensions add to more than $n+2$. The earlier arXiv:2308.03085v1 §5 wording omits “disjoint” in its question line but supplies that context immediately afterwards. In the published contract disjointness is about the two truncations, not simply the centres being different disjoint faces of the uncut polytope. We use the published contract.

https://journals.sns.it/index.php/annaliscienze/article/download/6918/2376/4692#page=13

## 1. The old polar and the two new normals

Let $P$ be the old monotone polytope, with inequalities $a\cdot x\le1$ for its primitive facet normals. Write $Q=P^\circ$ for the lattice polar. Its vertices are those normals, it is simplicial, and the vertices of each facet form a lattice basis. For each centre $F_i$, let $A_i\subset\operatorname{Vert}(Q)$ be the set of the $k_i$ normals of facets containing $F_i$, and put $w_i=\sum_{a\in A_i}a$. The cut keeps $w_i\cdot x\le1$. Pelayo–Santos Lemmas 3.7 and 3.8 give, for every old vertex $x\in P$,
\[
w_i\cdot x=
k_i\ \text{if }x\in F_i,\qquad
w_i\cdot x\le0\ \text{if }x\notin F_i. \tag{1}
\]
Equivalently, for a facet of $Q$ with supporting functional an old vertex of $P$, the value of $w_i$ is $k_i$ if that facet contains all of $A_i$, and at most zero otherwise. One facet of $Q$ cannot contain both $A_1,A_2$, because its old supporting vertex would belong to both centres.

The polytope $P'$ obtained after both cuts is again monotone. Indeed each disjoint cut is local, so near one cut the other does not change the geometry of the original; both new facets still lie at lattice distance one and have no intersection. The old facets are retained, as truncation of a face of codimension at least two deletes no old facet, and two disjoint simultaneous truncations leave the surviving part of each old facet nonempty. For the latter, an old facet intersects each removed cap in a proper subset: otherwise all its vertices lie in the cap of that blow-up, which by (1) would put the old facet in its codimension-at-least-two centre. A connected facet cannot be covered by two disjoint proper closed subsets. Thus the vertices of $Q'=(P')^\circ$ are the old normals together with $w_1,w_2$. The new normals are primitive since their summands are a subset of the normals in a basis at a vertex of the respective centre.

On $P'$ the functional $(w_1+w_2)\cdot x$ is strictly less than $2$ because equality would require intersection of the two new facets. Its maximum is an integer, since $P'$ is a lattice polytope. Hence $w_1+w_2\in Q'$. The only interior lattice point of this polar is zero. Any boundary lattice point is an old or new vertex, since every polar facet is a simplex spanned by a lattice basis and a lattice point on it has nonnegative integral coefficients summing to one. The sum is neither $w_1$ nor $w_2$, because neither summand is zero. Thus
\[
w_1+w_2\ \in\ \{0\}\ \cup\ \operatorname{Vert}(Q). \tag{2}
\]
Conversely, for two individually feasible cuts, either alternative in (2) makes the closed caps $\{x\in P:w_i\cdot x\ge1\}$ disjoint, since the corresponding sum evaluates at most one everywhere on $P$. This characterization goes beyond the adjacent-edge special case and is used only as a reduction here.

## 2. The sum is an old vertex

Suppose $w_1+w_2=c\in\operatorname{Vert}(Q)$. Every facet $G$ of $Q$ containing $c$ contains at least one $A_i$: its supporting old vertex $x$ has $x\cdot c=1$, which by (1) is impossible if neither set is contained. As noted above, such a facet contains exactly one of the two sets. In particular, every member of $A_1\cap A_2$ belongs to all facets at $c$. The intersection of those facets is the vertex $c$, so $|A_1\cap A_2|\le1$.

Take one such facet $G$ containing $A_i$. Choose $a\in A_i$ different from $c$ (possible since $k_i\ge2$). The ridge of this simplicial facet obtained by deleting $a$ contains $c$. The other facet across that ridge contains $c$, omits $a$, and differs from $G$ by one vertex. It must therefore contain the other set $A_j$. It follows that $|A_1\cup A_2|\le n+1$ since the union is contained in the union of the two facets. Adding the possible one common generator gives $k_1+k_2\le n+2$.

## 3. The sum is zero

Suppose $w_1=-w_2=w\ne0$. Let $\pi$ be projection onto the quotient by the line $\mathbb R w$, and let $R=\pi(Q)$, an $(n-1)$-polytope with zero in its interior. Let $\Delta_i=\operatorname{conv}(\pi(A_i))$. Each $\Delta_i$ is a $(k_i-1)$-simplex with zero in its relative interior. Indeed $A_i$ lies in a facet basis of $Q$ and is linearly independent, and its only linear relation after projection is the positive sum of all its generators. There is no affine dependence because that relation has nonzero coefficient sum.

A facet of $Q$ exposed by an old vertex $x$ with $x\cdot w>0$ contains $A_1$, and a facet exposed by $x\cdot w<0$ contains $A_2$, by (1). Projecting the positive facets covers $R$: on the line over any point in $R$, the upper endpoint (in direction $w$) lies on a facet whose normal evaluates positively on $w$. Otherwise a sufficiently small move in that direction would satisfy each active facet inequality and, by finiteness and strict slack, every inactive one. The negative facets likewise cover $R$ by projection of the lower endpoints. Each of these projected facets is a full $(n-1)$-simplex, since the original facet hyperplane has direction space transverse to $w$. Accordingly we have two finite covers of $R$ by simplices, one in which every simplex contains the projected vertices of $A_1$, and the other in which every simplex contains the projected vertices of $A_2$.

For any facet $S$ of $R$, at least one simplex in the first cover meets $S$ in dimension $n-2$ (otherwise a finite union of smaller affine faces would cover $S$). This intersection is a facet of that simplex. It contains all but at most one projected vertex of $A_1$, and at least one of these vertices has to be omitted because their convex hull contains the origin, which is interior to $R$. Thus $S$ contains exactly $k_1-1$ of the projected $A_1$ vertices. The same argument in the second cover gives exactly $k_2-1$ of the projected $A_2$ vertices. This conclusion holds for *every* facet $S$ of $R$.

We now show $A_1\cap A_2=\varnothing$. Suppose $a$ belongs to both. Choose a facet $S$ of $R$ omitting $\pi(a)$; a point cannot belong to all facets of a positive-dimensional bounded polytope. In each $A_i$ the only generator whose projection is omitted is $a$. A supporting hyperplane of $R$ at $S$ lifts to a supporting hyperplane of $Q$. Its face contains both $A_1\setminus\{a\}$ and $A_2\setminus\{a\}$, because their projections lie in $S$. Place this set of generators in any old facet basis containing that face. The exact relation
\[
2a=-\sum_{u\in A_1\setminus\{a\}}u-
     \sum_{u\in A_2\setminus\{a\}}u
\]
would give an odd coordinate at every generator occurring in exactly one of the two sets after deleting $a$. The coordinates of $2a$ in an integral basis are all even. Therefore the two sets after deletion coincide, forcing $A_1=A_2$ and $w_1=w_2$, a contradiction to opposite nonzero normals.

Finally take any facet of $R$ and lift its supporting hyperplane again. This old proper face of $Q$ contains $k_1+k_2-2$ distinct old vertices, by the preceding disjointness. It is contained in a simplicial facet with $n$ vertices. Therefore $k_1+k_2-2\le n$. The cases in (2) exhaust the original problem.

## Prior and evidence identity

The load-bearing published ingredients from Pelayo–Santos are the central normal criterion in Lemmas 3.7–3.8, the monotone simplex sharp examples in Theorem 1.4, and the separate vertex case in Corollary 1.3. The cardinality proof through the two projected covers and the facet-basis parity obstruction are additional. Casagrande, arXiv:math/0210348, and the opposite-ray constructions in arXiv:2301.00883 §3, give toric opposite-ray or primitive-pair structure but no such dimension bound for two codimension-unrestricted blow-downs. Searches on the DOI, author pages, later toric blow-up and primitive relation works, arXiv, MathDB, aiXiv, clawrXiv, Hexagon and GitHub/Lean yielded no exact same-range answer. Lorenz–Paffenholz smooth-reflexive lists, based on Øbro arXiv:0704.0049, were used for navigation. The small-dimension diagnostic under QDL_22533_WORK is not a dependency of the all-dimensional proof. No numerical inference is used in any step above.
