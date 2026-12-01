# All facets of the single-output bi-causal polytope

[Research question card](../../../problems/open-systems/all-facets-of-the-single-output-bi-causal-polytope-3af1600e-356.md)

## Original problem

Derive all facet-defining inequalities for the n-party single-output bi-causal correlation polytope, including beyond the minimally strong graphical inequalities and twisted cylinder.

All n>=2, actual scenarios of Definitions 1 and 10 with public ordered sender-receiver labels, binary x and output, arbitrary bicausal split/resource. Full correlation polytope matters in addition to the not-strong digraph image.

[Published flow p.15 Section 6 second explicit problem, Definitions 1,10-12, Theorem 5, curvilinear cases Theorem 6 and Fig.8; preprint Section 6 https://arxiv.org/html/2511.22552v1#S6](https://doi.org/10.1016/j.jlamp.2026.101133)

## Result

On ordered sender–receiver pairs $e=(s,r)$, set $p_e^x=P(A=0\mid S=s,R=r,X=x)$ for $x\in\{0,1\}$. Use a nonempty arc support $F$ of size at most $4n-6$. Choose $|F|$ linearly independent directed-cut incidence rows of subsets that are nested or disjoint, each subset avoiding a fixed vertex, with either cut orientation allowed. Solve $Aw_F=\mathbf{1}$, extend $w$ by zero off $F$, and retain it when all entries on $F$ are positive and the minimum nontrivial directed-cut weight is at least one. The non-coordinate facets are precisely

$$
\sum_{e\in F}w_e\sigma_e(p_e^0-p_e^1)\leq\sum_{e\in F}w_e-1,\qquad \sigma_e\in\{-1,1\},
$$

after merging identical rows. Add the coordinate facets $0\leq p_e^x\leq 1$.

## Proof and verification

**Original question.** Baumeler, Tselentis and Wolf, [*Graphical Tests of Causality*, JLAMP 151 (2026), 101133, §6](https://doi.org/10.1016/j.jlamp.2026.101133), [arXiv:2511.22552v1 §6](https://arxiv.org/html/2511.22552v1#S6), ask for all facet-defining inequalities of their single-output bi-causal correlation polytope. The operative scenario is Definitions 1 and 10, with public distinct sender and receiver labels, binary sender input and binary receiver output, and a mixture over bipartitions independent of the settings. Their Theorem 5 identifies the associated digraphs as those that are not strongly connected. This note supplies all graph facets and the full return to the original probabilities.

**Scope.** For every \(n\ge2\), the procedure in §1 generates precisely all facets, with a structural bound \(4n-6\) on the number of nonzero arc weights and \(2^{O(n\log n)}\) candidate systems. It also determines exactly which members of the cycle-plus-antipodal-match family containing the original Fig. 8 twisted cylinder give the corresponding graphical facet.

## 1. Explicit enumeration

Let \(V=[n]\), \(E=\{(s,r):s,r\in V,\ s\ne r\}\), and \(d=|E|\). Use \(p^x_e=p(A=0\mid S=s,R=r,X=x)\) for \(e=(s,r)\). Write \(\delta^+(U)\) and \(\delta^-(U)\) for the arcs leaving and entering \(U\), respectively. Fix any distinguished \(o\in V\). A laminar family of subsets of \(V\setminus\{o\}\) is one in which overlapping sets are nested.

Here is a recipe using only arc sets, laminar families, exact linear algebra and directed cuts.

1. Choose a nonempty \(F\subseteq E\) with \(|F|\le4n-6\). Choose \(|F|\) distinct pairs \((U,\epsilon)\) with \(U\) a nonempty subset of \(V\setminus\{o\}\) and \(\epsilon\in\{+,-\}\), such that the underlying sets form a laminar family. Both signs of the same underlying set are permitted.
2. Form the square matrix whose rows are the arc incidence vectors \(1_{\delta^\epsilon(U)}\) restricted to \(F\). If it is invertible, solve \(A w_F=\mathbf 1\) and put \(w=0\) off \(F\). Retain \(w\) exactly when its components on \(F\) are strictly positive and the minimum weight of a nontrivial directed cut is at least 1.
3. For each retained \(w\), and every sign choice \(\sigma\in\{-1,1\}^{F}\), include the facet
   \[
   \sum_{e\in F} w_e\sigma_e(p^0_e-p^1_e)\ \leq\ \sum_{e\in F} w_e-1 .
   \tag{1}
   \]
   Include also the coordinate facets \(0\le p_e^x\le1\). Identical rows from different choices are merged.

The related digraph polytope has nontrivial facets \(\sum_e w_e x_e\le\sum_e w_e-1\), with the same retained \(w\). Its coordinate facets are \(x_e\ge0\) for all \(n\), and \(x_e\le1\) for \(n\ge3\).

## 2. The graph facets from directed cuts

A digraph is not strongly connected exactly when some nonempty proper \(U\subset V\) has all its arcs leaving \(U\) absent. For example a sink component of its condensation supplies such a \(U\). The graph polytope \(Q\) is the convex hull of the indicators of these digraphs. In the complementary coordinates \(y_e=1-x_e\), write
\[
D=\operatorname{conv}\{1_{\delta^+(U)}:\varnothing\ne U\subsetneq V\}
      +\mathbb R_{\ge0}^{E}.
\]
Then \(1-Q=D\cap[0,1]^E\). The nontrivial inclusion follows directly. If \(y=b+h\in D\cap[0,1]^E\), choose a random directed cut with expected indicator \(b\). For each arc \(e\) absent from that cut, add it with probability \(h_e/(1-b_e)\), ignoring this prescription when \(b_e=1\) because absence has probability zero. The resultant binary missing-arc vector contains the chosen cut and has expectation \(y\). The converse follows from the definition of \(D\). In particular \(Q\) is closed under decreasing coordinates within the cube.

The directed cut covering polyhedron is
\[
W=\{w\ge0 : w(\delta^+(U))\ge1\text{ for all }\varnothing\ne U\subsetneq V\}.
\tag{2}
\]
On the nonnegative orthant, \(D\) is equivalently defined by \(w\cdot y\ge1\) for all \(w\in W\). Indeed, a separating normal for a point outside \(D\) can be taken nonnegative because \(D\) is upward closed. Its minimum over \(D\) is its minimum over the directed cuts. If it separates a nonnegative point, this minimum is positive, so normalize it to 1. In particular each non-coordinate facet of \(D\) can be normalized in this way. A supporting inequality with minimum zero and nonnegative normal is a coordinate inequality or a sum of them.

For \(w\in W\) let \(F=\operatorname{supp}(w)\). Its inequality \(w\cdot y\ge1\) defines a facet of \(D\) exactly when the tight cut vectors, restricted to \(F\), linearly span \(\mathbb R^F\). If there are tight cuts, its equality face is their convex hull plus the orthant on \(E\setminus F\). The affine dimension of the restricted tight vectors is their linear rank minus one, since all lie in the affine hyperplane \(w_F\cdot y_F=1\); the orthant adds \(d-|F|\) dimensions. The stated rank criterion is also exactly the vertex criterion for \(w\in W\). Full rank fixes all positive entries and the zero entries are fixed in any convex representation of \(w\) within \(W\). In the absence of full rank, a nonzero perturbation in the nullspace of the tight rows on \(F\) can go in both directions while preserving positivity on \(F\) and all finitely many initially strict cut inequalities.

Each normalized facet of \(D\) just described remains a facet after intersection with the cube. In fact its relative interior meets \((0,1)^E\). For a positive coordinate \(e\in F\), at least one tight cut has \(e\) in it, by the rank criterion. For every coordinate \(e=(u,v)\), at least one tight cut omits \(e\). Otherwise every tight set \(U\) would exclude \(v\), and no outgoing arc of \(v\) would appear in any tight cut. But (2) for \(\{v\}\) requires a positive outgoing arc of \(v\), contradicting the rank criterion. Thus the average of all tight cut indicators is less than 1 in every coordinate and positive on \(F\). On zero-weight coordinates one can add small strictly positive increments. This gives a point on the facet in the open cube. Mix this point with a sufficiently small positive proportion of a relative interior point of the facet to reach its relative interior while staying in the open cube. Conversely a full-dimensional intersection of polyhedra has only facets lying in some defining facet hyperplane of the factors. Here full dimension follows, for instance, because \(Q\) contains the simplex of the zero graph and the single-arc graphs. The coordinate facets of \(Q\) follow from those same graphs at \(x_e=0\), and from the graph consisting of \(e\) and the graphs adding one other arc at \(x_e=1\) for \(n\ge3\). At \(n=2\), \(Q\) is the simplex \(x\ge0,\ x_1+x_2\le1\), and the upper coordinate inequalities are redundant.

## 3. Laminar restriction with fixed root

Reexpress every outgoing cut as a signed cut of a set not containing \(o\). Outgoing cuts from sets containing \(o\) are incoming cuts into their complements. Let \(w\) be a vertex of \(W\); its tight signed cuts have full rank restricted to \(F\) as above. We show that a full-rank subset can always be chosen laminar.

For overlapping sets \(U,V'\) not nested, let \(I=U\cap V'\), \(P=U\setminus V'\), \(R=V'\setminus U\), and \(O=V\setminus(U\cup V')\). For two outgoing cuts, add the cut vectors at \(I\) and \(U\cup V'\). Their sum is at most the original sum componentwise, the difference being the indicators of arcs between \(P\) and \(R\) in both directions. The same holds for two incoming cuts by reversing arcs. For opposite signs, take outgoing at \(P\) and incoming at \(R\), where \(U\) was the outgoing set. The difference between original and replacement sums is precisely the arcs between \(I\) and \(O\) in both directions. All replacement cuts are of nonempty sets omitting \(o\), and have capacity at least 1. The original capacity sum is 2 for a tight pair. Hence both replacements are tight, and the componentwise dominance becomes equality after restriction to \(F\).

For clarity, choose a vector \(c\) in the interior of the cone generated by all restricted tight rows, outside the spans of all subsets of fewer than \(|F|\) rows. Such a vector exists because the cone is full-dimensional and there are finitely many proper spans. Represent \(c\) as a nonnegative combination of tight rows. The set of coefficient vectors for this representation is compact, because the sum of coefficients is fixed by dotting with \(w_F\). Minimize the sum of coefficients weighted by \(g(U)=|U|(n-|U|)\). If two crossing sets still have positive coefficients, shift their smaller coefficient to the two uncrossed cuts using the equality on \(F\). For the same-sign move the decrease in the sum of the two \(g\) terms is \(2|P||R|>0\). For the opposite-sign move the decrease is \(2|I||O|>0\), since \(o\in O\). Either move contradicts minimality. Thus the support of a minimizing combination is laminar. By the choice of \(c\), the supported rows span \(\mathbb R^F\), so select a basis.

A laminar family of nonempty subsets of an \((n-1)\)-element set has at most \(2n-3\) different sets. One proof enlarges it by all singleton subsets and the whole set, then represents inclusion as a rooted tree with \(n-1\) leaves and at least two children at every internal node. Each set contributes at most two distinct signed rows, so \(|F|\le4n-6\). This proves completeness of Steps 1–2. Conversely each retained weight has independent tight rows spanning \(\mathbb R^F\), so it gives a facet by §2. This enumerates from structural certificates of linear size in the party count. To bound the search, choose at most \(4n-6\) arcs from \(n(n-1)\), and enumerate laminar families using rooted ordered tree shapes on at most \(2n-3\) nodes with labeled singleton leaves, deleting unneeded nodes and selecting signs. There are \(2^{O(n\log n)}\) candidates. Each cut-feasibility check is the minimum over the \(2(n-1)\) directed \(o\)-to-\(v\) and \(v\)-to-\(o\) minimum cuts, since every nontrivial cut separates \(o\) and at least one other vertex in one of those directions. Each capacity and matrix solution is rational, with bit lengths \(O(n\log n)\) by the determinant bounds for the \(0/1\) cut matrices.

## 4. Return to single-output probabilities and exactness of lifting

Let \(x_e=|p^0_e-p^1_e|\). Under a fixed bi-causal split with earlier subset \(U\), no signal can be sent from its complement into \(U\), so the corresponding differences vanish on this forbidden cut. Within a permitted entry the absolute difference is at most 1. Averaging the split model and using the triangle inequality gives \(x\le\sum_B \nu_B x^{(B)}\) coordinatewise for some \(x^{(B)}\) in the allowed cut faces. By down-closure \(x\in Q\).

Conversely, for \(x\in Q\), choose a random not-strong digraph with arc marginals \(x_e\). Before learning the settings, choose for each such graph a split that forbids a missing cut direction. For entry \(e\) when its arc is present, use the deterministic binary response \((p'^0_e,p'^1_e)=(1,0)\) or \((0,1)\), matching the sign of \(p^0_e-p^1_e\). When its arc is absent, use the same probability for both settings:
\[
p'^0_e=p'^1_e=\frac{\min(p^0_e,p^1_e)}{1-x_e}.
\]
The ratio is in \([0,1]\), and when \(x_e=1\) the absent event has probability zero. This reproduces the two target probabilities by averaging for every pair and setting. No forbidden signal is used. Because the public labels and the selected graph are available within the corresponding conditional kernels, grouping graphs by their chosen split yields precisely a model as in Definition 10. Thus the actual correlation polytope is \(\{p\in[0,1]^{2d}:|p^0-p^1|\in Q\}\), which is exactly the system (1) and the probability coordinate inequalities.

Every lifted row in (1) defines a facet. For its graph facet choose a relative interior point \(x\in(0,1)^E\) as in §2. Extend the chosen signs to all arcs and set \(p^0_e=(1+\sigma_e x_e)/2\) and \(p^1_e=(1-\sigma_e x_e)/2\). This places \(p\) strictly inside its probability cube and inside one region of fixed difference signs. Locally the signs do not change, and the mean coordinates \((p^0+p^1)/2\) are independent of variations in the signed differences. Vary differences along the graph facet and vary the means freely in a small open set. The lifted equality then has dimension \(2d-1\). For any probability coordinate inequality, fix that coordinate at its endpoint and take its paired coordinate close to it, with all other coordinates close to \(1/2\). A face point with all other coordinates strictly interior and \(\sum_e|p^0_e-p^1_e|<1\) then has a relative neighborhood satisfying every constraint, since the absolute differences lie in the simplex of the zero and single-arc graphs. Thus each probability coordinate inequality is also a facet, including \(n=2\). The displayed halfspaces characterize a full-dimensional polytope and every row is a facet, which proves the requested exhaustion.

## 5. An infinite family through the twisted cylinder

For \(m\ge2\), use \(n=2m\) cyclic labels, with arcs \(h_i:i\to i+1\) and \(v_i:i\to i+m\) modulo \(2m\). The second family is a bidirectional antipodal matching. At \(m=2\), grouping antipodal pairs as the two sides gives the Fig. 8 twisted cylinder: the two parallel arcs go in one direction between the sides and the crossed arcs go in the other. Put \(w_e=1/2\) on all \(4m\) of these arcs and zero elsewhere. Every nontrivial cut has at least one \(h\) arc. If it has exactly one, the cut side is a proper contiguous interval of the cycle, so it is not invariant under the antipodal map and at least one \(v\) arc also crosses. Thus the minimum cut capacity is 1, attained by any singleton.

The tight singleton outgoing, singleton incoming, and antipodal pair cuts yield respectively
\[
h_i+v_i=1,\qquad h_{i-1}+v_{i+m}=1,\qquad h_i+h_{i+m}=1
\]
for any weights on this support satisfying those tight equations. Here the same symbols denote the unknown weights. It follows that \(h_{i-1}=h_{i+m}\) and \(h_i+h_{i-1}=1\). For even \(m\), the first equality relates opposite parities in the alternating sequence, so all \(h_i=v_i=1/2\). These rows alone have full rank. The resulting graph facet is \(\sum_{e\in F}x_e\le4m-2\), and the all-positive sign lift has winning probability threshold \(1-1/(4m)\) for uniform choice of one of the \(4m\) arcs and a fair sender bit. This is \(7/8\) at \(m=2\), and gives a facet at every number of parties divisible by 4.

For odd \(m\), all tight cuts preserve the alternating perturbation \(h_i=1/2+t(-1)^i\), \(v_i=1/2-t(-1)^i\). To check exhaustion of the tight cuts, they have two arcs in the unweighted support. A cut with one \(h\) arc is a contiguous interval, and the number of outgoing \(v\) arcs of a contiguous interval of length \(j\) is \(\min(j,2m-j)\); this follows by counting antipodal pairs with precisely one endpoint in the interval. Thus one outgoing arc of each type occurs only for singletons or their complements. A tight cut with two \(h\) arcs and no \(v\) arcs has an antipodal-invariant side, so those \(h\) arcs have antipodal tails and their perturbations cancel when \(m\) is odd. The other cuts are strictly slack at \(t=0\), and remain feasible for sufficiently small positive and negative \(t\). The normalized weight is not extreme in this case, and its inequality does not define a facet. For verification, exact ranks of all tight cut vectors on the support at \(n=4,6,8,10,12,14\) are respectively \(8,11,16,19,24,27\), consistent with both parts.

**Prior and scope.** The source's [Theorem 6](https://arxiv.org/html/2511.22552v1#S4.SS3) and its Fig. 8 give selected facet families and the four-party cylinder. The known [minimum strongly connected spanning subgraph relaxation](https://www.contrib.andrew.cmu.edu/~ravi/ipl21.pdf#page=2) is exactly the covering polyhedron (2) and [classical directed network design](https://viswa.engin.umich.edu/wp-content/uploads/sites/169/2014/08/deg-bnd-siam.pdf) supplies the context for cut uncrossing. The direct clipped-polytope facet return, explicit signed laminar enumeration with nonredundancy, and exact return to the bi-causal conditional probabilities are proved here. [The external source-digraph solution](https://the-omega-institute.github.io/trureturing-mdbook/Problems/baumeler-tselentis-wolf-2025-source-digraph-polytope.html) answers the distinct definite-causality question in the same §6. The cylinder family is included in this same complete facet result.
