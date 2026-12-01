# Eventual consistency for every interior parameter of the original five-leaf family

[Research question card](../../../problems/graphs-and-geometry/eventual-consistency-for-every-interior-parameter-of-the-original-five-leaf-family-75c5f13b-519.md)

## Original problem

For five taxa, the unrooted tree T_1 with splits {1,2}|{3,4,5} and {1,2,3}|{4,5}, i.i.d. r-state symmetric (Neyman/CFN for r=2, JC-type for r=4) site evolution with the two-parameter branch-length family of arXiv:1706.05568 on [0,1/r]^2, and I_k(r) the set of parameters where MP on k-tuple-site data is statistically inconsistent: does Leb(I_k(r)) -> 0 as k -> infinity for r=2 and r=4?

Parameter square [0,1/r]^2 as in arXiv:1706.05568 §2-3; k-tuple sites formed by concatenating k i.i.d. sites into one character over the alphabet of size r^k.

[Section 3, Discussion (arXiv:1706.05568)](https://arxiv.org/abs/1706.05568)

## Result

**Theorem.** Let the true tree have cherries $\{1,2\}$, $\{4,5\}$ and middle leaf $3$, with $p$ on the edges to 1 and 4 and $q$ on all other edges. Under the source's i.i.d. symmetric $N_r$ model, for each $0<p,q<1/r$ the true tree uniquely minimizes the expected unit-cost parsimony score of the $k$-tuple character for all sufficiently large $k$. Consequently the Lebesgue area of the original inconsistency region tends to zero.

## Proof and verification

Original: Galla–Wicke–Fischer, [arXiv:1706.05568v3, §3 pp. 28–29, paragraph referring to Table 8](https://arxiv.org/pdf/1706.05568v3#page=28), for the generating tree of Fig. 6 and Table 8 on pp. 11 and 23. [Version of record, Bull. Math. Biol. 81 (2019) 1173–1200](https://link.springer.com/article/10.1007/s11538-018-00552-2). Table 8 refers to the original family with \(p\) on leaves 1 and 4, and \(q\) on the other five edges. The separate Fig. 12 family uses other pendant assignments. The conjecture is that the area of the inconsistency region for the Table 8 family tends to zero as \(k\to\infty\).

**Scope.** 原 Figure 6 的五叶树及完整参数正方形的面积结论。对每个内点、每个固定整数 \(r\ge2\)，所有足够大的 \(k\) 给唯一正确的期望最大简约树，故特别覆盖原题 \(r=2,4\)。端点参数可能有平局，其集合为零测。

**Theorem.** Let the true tree have cherries \(\{1,2\}\), \(\{4,5\}\) and middle leaf \(3\), with \(p\) on the edges to 1 and 4 and \(q\) on all other edges. Under the source's i.i.d. symmetric \(N_r\) model, for each \(0<p,q<1/r\) the true tree uniquely minimizes the expected unit-cost parsimony score of the \(k\)-tuple character for all sufficiently large \(k\). Consequently the Lebesgue area of the original inconsistency region tends to zero.

## 1. Pair events dominate all partitions favoring an incorrect topology

The five tuple states determine a partition of the leaves. Its parsimony score is the minimum number of edges across which the tuple state changes in an extension to the tree's vertices. With at most one nonsingleton block the score is the number of blocks minus one, independent of topology: use the repeated state (or one observed state if all distinct) at the internal vertices. The only other partition sizes are \(3+2\) and \(2+2+1\). For \(3+2\), the score is 1 if the split is in the tree and 2 otherwise; assigning the triple state to all internal vertices gives the latter upper bound. For \(2+2+1\), the score is 2 if the two paths connecting equal pairs are vertex disjoint and 3 otherwise. If the paths are disjoint, an edge separating them and the pendant edge of the singleton give the two changes. Conversely, two changes yield three monochromatic components, so each pair path is contained in its own component. The upper bound 3 always follows by assigning one of the pair states to all internal vertices. The two paths being disjoint is equivalent to the corresponding quartet split being displayed by the tree.

For any fixed competitor \(T'\), suppose a tuple partition has score strictly lower on \(T'\) than on the true tree. If it has sizes \(2+2+1\), its pair paths exhibit a quartet pairing that is mismatched on the true tree. If it has sizes \(3+2\), the two minimal subtrees spanning its blocks are disjoint on \(T'\) and intersect on the true tree. The equivalence with displaying the split follows by separating disjoint subtrees by an edge. A two-leaf path in the three-leaf subtree of the true tree then meets the other block's path, since the three-leaf subtree is the union of the three two-leaf paths. Thus here too the partition implies the two equalities of a mismatched quartet pairing. Every adverse score difference is \(-1\). There are just two mismatched pairings for each of the five quartets, so the union of adverse events is bounded by the sum of the probabilities of at most ten such pair-equality events.

For a quartet pairing \(ij|kl\), let \(b(ij|kl)\) denote the one-site probability that \(i,j\) have equal state and \(k,l\) have equal state, allowing the two pairs to share a state. Independence across sites makes the corresponding pair-equality event for tuple states have probability \(b(ij|kl)^k\).

## 2. A single dominant base for both quartets obtained by deleting a long leaf

Put \(s=1-rp\), \(t=1-rq\), \(h=r-1\), and \(j=r-2\). In the original square's interior \(0<s,t<1\). A branch of retention \(L\) has transition \(L I+(1-L)\boldsymbol1\boldsymbol1^{\mathsf T}/r\). Thus retentions multiply when an edge path is suppressed. For a true quartet \(12|34\), write its four pendant retentions as \(L_1,\ldots,L_4\) in that order and its internal retention as \(e\). After multiplying probabilities by \(r^2\), its matching pair-equality event has value
\[
 (1+hL_1L_2)(1+hL_3L_4).
\]
For a cross pairing \(13|24\) the corresponding value is
\[
 1+h\,e(L_1L_3+L_2L_4)+h(1+j e)L_1L_2L_3L_4. \tag{1}
\]
Indeed, conditional on the two internal states \(A,B\), the two cross pair events are independent and their probabilities are \((1+L_iL_j Z)/r\), with \(Z=r\mathbf1_{A=B}-1\). One has \(\mathbb E Z=h e\), \(\mathbb E Z^2=h(1+j e)\). For the matching pairing, both conditional pair probabilities are constant and the events are conditionally independent.

Deleting either long leaf gives by symmetry the same true matching value
\[
 \mathcal A=(1+h t^3)(1+h s t),
\]
because the quartet has pendant retentions \((t^2,t,s,t)\) and internal retention \(t\) in split order. The following lists all mismatched values, using the two possibilities for each deletion type. These follow from (1) with the effective retentions shown, after removing the indicated leaf and suppressing the resulting degree-two vertex. For each value \(X\), the probability is \(X/r^2\).

| Leaf deleted | Four pendants in split order | Internal | \(X\), first pairing | \(X\), second pairing |
|---|---|---|---|---|
| 1 or 4 | \((t^2,t,s,t)\) | \(t\) | \(1+h(s+1)t^3+h(1+j t)s t^4\) | \(1+h(t^4+s t^2)+h(1+j t)s t^4\) |
| 3 | \((s,t,s,t)\) | \(t^2\) | \(1+h(s^2t^2+t^4)+h(1+j t^2)s^2 t^2\) | \(1+2h s t^3+h(1+j t^2)s^2t^2\) |
| 2 or 5 | \((st,t,s,t)\) | \(t\) | \(1+h(s^2t^2+t^3)+h(1+j t)s^2t^3\) | \(1+h(s t^3+s t^2)+h(1+j t)s^2t^3\) |

All six satisfy \(X<\mathcal A\) on the interior. For the first row, the differences divided by \(h\) are, respectively,
\[
 st(1-t^2)+j(1-t)s t^4,\qquad
 (1-t)(t^3+st)+j(1-t)s t^4 ,
\]
both strictly positive. For the other two rows the differences divided by \(h\) are concave quadratics in \(s\), so can be bounded below by their chord between \(s=0\) and \(s=1\). Their values at these two endpoints, in table order, are
\[
\begin{array}{c|cc}
 &s=0&s=1\\ \hline
\text{row 2, first} & t^3(1-t) & t(1-t)^2\\
\text{row 2, second} & t^3 & t(1-t)(1-t^2)\\
\text{row 3, first} & 0 & t(1-t)(1-t^2)\\
\text{row 3, second} & t^3 & t(1-t)(1-t^2).
\end{array}
\]
Thus all interior differences are strict for every integer \(r\ge2\). The paired equalities at extra coarser partitions are not used in this comparison.

## 3. Return to expected parsimony and area

Every different binary tree fails to display at least one of the true quartets \(12|35\) obtained by deleting leaf 4 and \(23|45\) obtained by deleting leaf 1. To check this, start with \(12|35\) after deleting 4. Graft leaf 4 back to one of its five edges. Grafting onto leaf 5 gives the desired second quartet. Grafting onto leaf 3 gives \(25|34\) when leaf 1 is deleted. Grafting onto the internal edge or onto leaf 1 or 2 gives \(24|35\) when leaf 1 is deleted. Hence a competitor cannot preserve both.

Take for each \(T'\) one of these missing quartet splits, and its two equal pairs plus its singleton, as an exact \(2+2+1\) partition of tuple states. On it the score of \(T'\) exceeds the true score by 1. The probability of the pair equalities alone is \(A^k\), where \(A=\mathcal A/r^2\). To be the exact partition, there must be no equality between any two of the three prescribed blocks. Each additional block equality has one-site probability strictly smaller than \(A\), since all leaf states (and every assignment to the internal states) have strictly positive probability at interior parameters and some single-site assignment meets the pair equalities without that extra equality. Let \(\gamma<A\) be the maximum base for these extra equalities across the two distinguished partitions. A union bound gives probability at least \(A^k-3\gamma^k\) for the exact beneficial partition.

Let \(\beta=\max X/r^2\) over the six distinct expressions in the table. Then \(\beta<A\), and the total probability of adverse partitions is at most \(10\beta^k\) by Section 1. Therefore for every incorrect binary tree, the difference between its expected score and the true expected score is bounded below by
\[
 A^k-3\gamma^k-10\beta^k>0
\]
for all sufficiently large \(k\) at the fixed interior parameters. This establishes unique correct minimization. For each fixed \(k\), empirical mean scores converge almost surely to the expected scores as the number of independent nonoverlapping \(k\)-tuples tends to infinity. There are only 15 candidate trees. Thus unique expected minimization yields the statistical consistency needed here, with the sample-length limit taken separately for each \(k\). As \(k\to\infty\) the inconsistency indicators tend pointwise to zero on the interior. They are measurable since the expected scores are polynomials in \(p,q\) for each finite \(k\), and the boundary of the square has zero area. Dominated convergence gives the conjectured limit.

## Prior and evidence identity

Galla–Wicke–Fischer §§2–3 and Table 8 compare finite \(k=1,2,3\) and explicitly state the limit conjecture. The Springer public version-of-record preview gives the definitions and finite \(k\) scope at abstract/metadata level; the precise conjecture and Figure 6 are taken from the full arXiv v3. Steel–Penny [Mol. Biol. Evol. (2000), Theorem 3a and Appendix (b)](https://academic.oup.com/mbe/article/17/6/839/1037773) compare the powers of two-pair probabilities on *one quartet* and show individual four-taxon consistency is unchanged by \(k\)-tupling, so the dominant comparison here cannot be obtained by applying their theorem to each quartet. The new step is the strict comparison of the two one-long matching bases against every mismatched pairing of the five induced quartets, plus the adverse 3+2 probability reduction. Fischer [Ann. Comb. (2024), 2403.01282v5](https://arxiv.org/abs/2403.01282v5) studies data with a prescribed number of changes and NNI neighbors, a different class and comparison. The author publication list, current journal and preprint sources, native GitHub commits/issues/PR/code and Lean terms found no matching asymptotic five-taxon proof. This proof is analytic and uses no search grid for certification. The ancillary exact integer partition probe was used only to decide which comparison to prove.

Evidence: complete author proof for the exact Figure 6 / Table 8 original. It strengthens the area conclusion to eventual strict expected consistency at each interior parameter for any fixed \(r\ge2\).
