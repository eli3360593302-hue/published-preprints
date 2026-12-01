# Shifted vertical-strip LLT elementary coefficients can fail log-concavity and unimodality

[Research question card](../../../problems/paths-and-posets/shifted-vertical-strip-llt-elementary-coefficients-can-fail-log-concavity-and-unimodalit-d2922318-a99.md)

## Original problem

For every admissible vertical-strip LLT polynomial and each partition mu, writing the coefficient of e_mu in G(x;q+1) as a_mu(q)=sum_{j=0}^ell b_j q^j, is b_j^2≥b_{j-1}b_{j+1} for all 1≤j≤ell−1?

Use the actual skew vertical-strip/Schroeder class of the paper, ascending edges plus forced strict edges for reachability; count only ascending nonstrict edges in q. Ordinary Dyck paths are allowed. All partitions, with zeros interpreted as literal coefficient values. The purported location of the mode in the preceding sentence and the separate unimodality assertion are explicitly kept distinct.

[Open Problem 6.20 explicit second assertion, PDF p.43; Corollary 2.10, Section 2.10 and Definition of Schroeder graph.](https://arxiv.org/pdf/2004.09198v2#page=43)

## Result

Shifted vertical-strip LLT elementary coefficients can fail log-concavity and unimodality.

The coefficient log-concavity assertion in [Alexandersson–Sulzgruber, Open Problem 6.20, arXiv:2004.09198v2](https://arxiv.org/pdf/2004.09198v2#page=43) is false already for ordinary Dyck graphs. A graph on 18 vertices has elementary coefficient $q^3(17+9q+5q^2+q^3)$, with $9^2<17\cdot5$. A graph on 58 vertices has elementary coefficient $q^4(73+72q+98q^2+76q^3+35q^4+9q^5+q^6)$, which also refutes the standalone unimodality assertion in the same problem. Both graphs are disjoint unions of one complete graph and one path, each with its natural order.

## Proof and verification

**Scope.** The coefficient log-concavity assertion in [Alexandersson–Sulzgruber, Open Problem 6.20, arXiv:2004.09198v2](https://arxiv.org/pdf/2004.09198v2#page=43) is false already for ordinary Dyck graphs. A graph on 18 vertices has elementary coefficient \(q^3(17+9q+5q^2+q^3)\), with \(9^2<17\cdot5\). A graph on 58 vertices has elementary coefficient \(q^4(73+72q+98q^2+76q^3+35q^4+9q^5+q^6)\), which also refutes the standalone unimodality assertion in the same problem. Both graphs are disjoint unions of one complete graph and one path, each with its natural order.

## 1. One non-singleton fibre

For \(m\ge2\) and \(L\ge m\), use consecutive labelled intervals for the components of \(G=K_m\sqcup P_L\), where the labels of the path increase along it. There are no strict edges. This is a natural unit-interval graph, since any edge across a triple of increasing labels lies in the clique, where both shorter edges are present. Its Hessenberg row ends are \(h(i)=m\) for \(1\le i\le m\), \(h(i)=i+1\) for \(m<i<m+L\), and \(h(m+L)=m+L\). Thus it arises from an ordinary Dyck path under the original correspondence. Use the elementary shape \(\mu=(m,1^L)\).

By [the original Corollary 2.10 and Eq. (7)](https://arxiv.org/pdf/2004.09198v2#page=11), the coefficient of \(e_\mu(\mathbf x)\) in \(G_G(\mathbf x;q+1)\) is the generating polynomial of subsets of the upward-directed edges, each chosen edge costing \(q\), classified by the fibre sizes of the highest reachable vertex using those edges. Such a subset specifies the original orientation uniquely, by orienting every other edge downward.

The unique \(m\)-vertex fibre must lie entirely in one component. Every other component, if any, has all its vertices singleton. A component has all singleton fibres exactly when no edge is chosen: a chosen upward edge from \(i\) gives a greatest reachable label \(r>i\), and both \(i\) and \(r\) have maximum \(r\).

If the non-singleton fibre lies in the clique, it is the whole clique. Every vertex other than its greatest one then needs at least one outgoing selected edge, and that condition suffices: following ascending arcs must reach a vertex with no outgoing edge, so it reaches the greatest vertex. The \(m-1\) independent outgoing sets have respective sizes \(1,\ldots,m-1\). Thus this case contributes
\[
\prod_{j=1}^{m-1}\big((1+q)^j-1\big)
  =q^{m-1} \prod_{j=1}^{m-1}[j]_{1+q}.
\]
If the fibre lies in the path, all chosen edges decompose the path into runs, each with its unique highest reachable endpoint. Exactly \(m-1\) consecutive arrows must be chosen, and all others are absent. There are \(L-m+1\) choices of the run. The exact answer is therefore
\[
a_{(m,1^L)}(q)
 = q^{m-1}\left(L-m+1+\prod_{j=1}^{m-1}[j]_{1+q}\right).                 \tag{1}
\]

## 2. Original coefficient comparisons

- For \(m=4,L=14\), the bracket is \(11+(2+q)(3+3q+q^2)=17+9q+5q^2+q^3\). In the original indexing this gives \(b_3=17,b_4=9,b_5=5\), and \(b_4^2=81<85=b_3b_5\).
- For \(m=5,L=53\), the bracket is \(49+(2+q)(3+3q+q^2)(4+6q+4q^2+q^3)=73+72q+98q^2+76q^3+35q^4+9q^5+q^6\). Thus \(b_4>b_5<b_6\), and this three-degree valley also violates log-concavity.

The topic of the mode is separate. For example the earlier line-graph expansion [Alexandersson–Panova, arXiv:1705.10353v2, Proposition 44 in §5.3](https://arxiv.org/pdf/1705.10353v2#page=26) gives \(a_{(3)}(q)=q^2\) for the three-vertex line graph. Its sole mode is degree 2, as can also be seen directly from two chosen edges. That previously available formula already excludes the printed mode \(\lfloor3/2\rfloor=1\) in this example.

Prior-work check on 2026-12-01 covered the primary article and current preprint, both author records, and searches for this exact fixed-\(e_\mu\) coefficient problem, including GitHub/Lean and the bilingual V4 retrieval. Abreu–Nigro and the original Corollary 2.10 supply enumerations. Abdesselam's log-concavity has forest size in place of the fixed-shape orientation degree here. The recent elementary positivity theorem for circular LLT supplies neither bracket comparison. Formula (1) constructs the witnesses using the established orientation formula. The component enumerations also follow from the earlier path and clique formulas of A–P Proposition 44; the single adjustable path-run multiplicity in (1) supplies the strict violations.

CORESEARCH_27073_LITERAL_VERIFY.py checks both exact arrays by enumerating clique arc sets and combining the separate path fibre run count. It additionally enumerates every orientation of the 18-vertex graph, independently of the component formula.
