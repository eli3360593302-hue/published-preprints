# Literal counterexample to PPS Conjecture 3.28 and reconstruction with a two-hole bound

[Research question card](../../../problems/paths-and-posets/literal-counterexample-to-pps-conjecture-3-28-and-reconstruction-with-a-two-hole-bound-b8fefaed-f62.md)

## Original problem

A rectangular increasing tableau is uniquely determined by the literal tuple of promotion digraphs recording the upward crossing times and values under gromotion.

Increasing rows/columns, repeats permitted. Fixed ambient alphabet and rectangle for the robust intended comparison; report any shape-recovery or empty-tuple convention separately.

[PPS Promotion digraphs arXiv:2508.10969v2, Conjecture 3.28 p.18 and Definition 3.11](https://arxiv.org/pdf/2508.10969v2#page=18)

## Result

The literal conjecture is false on a $1\times3$ rectangle with fixed $q=4$. If one imposes $r\ge2$, the results below reconstruct $T$ uniquely against every other rectangular increasing tableau with the same original data when any of the following holds:

## Proof and verification

Original contract: Patrias, Pechenik and Striker, [Promotion digraphs, arXiv:2508.10969v2](https://arxiv.org/pdf/2508.10969v2#page=18), Conjecture 3.28, compares rectangular increasing tableaux with the same tuple of promotion digraphs. Section 3.1, PDF p.11, defines \(\operatorname{Inc}^{q}(\lambda)\) using entries from \([q]\); the separately named packed subclass requires every element of \([q]\) to occur. In Definition 3.11, PDF p.13, the vertex set of every graph is \([q]\), and the arrow \(\alpha\to\beta\) in \(\operatorname{prom}_i\) records an upward move from row \(i+1\) to row \(i\) at the switch of \(\beta\) in round \(\alpha\), with \(i\ge1\). The conjecture gives no lower bound on the number of rows and does not impose packedness. The production acceptance is an all-rectangle theorem or a same-shape, same-alphabet counterexample.

**Scope.** The literal conjecture is false on a \(1\times3\) rectangle with fixed \(q=4\). If one imposes \(r\ge2\), the results below reconstruct \(T\) uniquely against every other rectangular increasing tableau with the same original data when any of the following holds:

1. The first \(q\) gromotions of \(T\) never have more than two holes at once. In particular \(rc-|\operatorname{supp} T|\le1\) suffices, for any \(r\ge2,c,q\), with or without missing labels.
2. Each label of the \(K\)-evacuation \(E(T)\) has multiplicity at most two. This also gives examples with arbitrarily many repeated labels, in every fixed height \(r\ge2\).
3. On running the row procedure below on the graph tuple, the prescribed row size determines all its unbound membership bits. The procedure takes \(O(rq^2)\) elementary operations for the \(r-1\) graphs given by incidence tables.

The unrestricted problem for at least two rows remains open here. In particular, our result does not settle all packed rectangles or the three-row \(K\)-promotion period conjecture.

## 1. One row

Take the distinct \(T=(1,2,4)\) and \(T'=(1,3,4)\), both in \(\operatorname{Inc}^4(1\times3)\). They have the same minimum and maximum. Gromotion acts on the given diagram without changing its shape, so neither tableau ever has a move from a second row. Every graph of Definition 3.11 is the edgeless graph with vertex set \([4]\), for both tableaux. If one keeps only the indices \(1\le i<r\), both graph tuples are empty. More generally, at fixed \(c,q\), all \(\binom qc\) increasing \(1\times c\) fillings have identical data. There is only one packed filling at fixed shape and alphabet, when \(q=c\).

## 2. Row-membership bits through a whole gromotion sweep

Let \(r\ge2\) and \(T\) be rectangular. In round \(\alpha\) the order of the ambient labels is
\[
\alpha,\alpha+1,\ldots,q,1,\ldots,\alpha-1.
\]
If \(\alpha\) is present, its unique copy in the northwest box is replaced by a hole. We switch with the subsequent labels in this order and fill the last hole in the southeast box with \(\alpha\). An absent \(\alpha\) gives no moves. The support is unchanged as a set of names at whole round boundaries: \(\alpha\), if present, is replaced at the end, and a switch of any other present label leaves it present in at least one box. Indeed, if a copy of that label switches to a hole, an old hole adjacent to that copy switches to the label. A nonempty phase ends with holes at maximal boxes of the whole rectangle, hence with its unique southeast hole. Nonemptiness is maintained because every disappearing hole during a switch has at least one new hole immediately to its right or below it. The explanation of these directions follows in the next paragraph. By PPS v2 Lemma 3.23, the successful phases are precisely the positive-outdegree vertices in any one of the boundary graphs, since an active flow from northwest to southeast crosses every row boundary. Thus the support is available from the graph tuple alone.

In a given round, use the **starting** tableau of that round to define the Young prefix \(J\) of cells whose labels strictly precede the current switch label \(\beta\) in the cyclic order. Before the switch, cells outside \(J\) still carry their starting labels, while \(J\) is occupied by earlier labels and holes at maximal cells of \(J\). This follows inductively. A new \(\beta\)-cell is a maximal cell of the larger prefix \(J'\) obtained by admitting \(\beta\), and every adjacent earlier hole is directly above it or to its left, since \(J\) is an ideal. An old hole not filled by the switch remains maximal in \(J'\), because a new cell above it in the poset would first add an immediate successor. Replaced \(\beta\)-cells are maximal in \(J'\). This proves the invariant starting from the initial hole, including a skipped switch or an inactive round. As a result, just before each switch each row has at most one hole and at most one current copy of \(\beta\). If a row contains both, they are adjacent, the hole being at the last cell of the earlier prefix in that row and \(\beta\) immediately after it. They switch horizontally irrespective of any vertical events.

For row \(j\), use \(x=[\beta\text{ present in row }j]\) and \(h=[\text{hole present in row }j]\) just before a switch. The measured bits are
\[
I=[\alpha\to\beta\text{ in }\operatorname{prom}_{j-1}],\qquad
O=[\alpha\to\beta\text{ in }\operatorname{prom}_{j}],
\]
where graphs outside \(1,\ldots,r-1\) are edgeless. Thus \(I\) detects the \(\beta\) in row \(j\) moving upward into row \(j-1\), and \(O\) detects a copy from \(j+1\) moving up to fill the hole of row \(j\). The guards are \(I=1\Rightarrow x=1\) and \(O=1\Rightarrow h=1\). The update, in the order “label bit, hole bit,” is
\[
(x',h')=
\begin{cases}
(x,h)&\text{if } I=O=0,\\
(h,x)&\text{if } I=1\text{ or } O=1.
\end{cases}
\]
If both input bits are 1, horizontal switching preserves both bits, and any vertical moves also leave one copy of each symbol in the row. If just \(x=1\), the copy can leave the row only upward, in which case it is replaced by a hole. If just \(h=1\), the hole can be filled only from below, in which case no hole remains in this row. The case of two zeros has no event. Other label bits are unchanged at this switch.

Start the computation for each row with a named unknown bit for each label of \([q]\). At the start of phase \(\alpha\) the old \(\alpha\)-bit is constrained to be 1 only in the first row and only if \(\alpha\) is in the detected support. Replace it by the prescribed initial hole bit. Between these endpoints, the formulas above simply exchange or retain bit names; a guard constrains the corresponding bit name to 1. At the end of the phase, constrain the hole bit to be 1 only in the last row and only for active \(\alpha\); enter this same value as the new membership bit of \(\alpha\). Guard constraints on a bit immediately apply back to its initial named variable. Starting data from a real tableau are consistent. At the end, let \(K_j\) be the number of initial variables constrained to 1 and \(F_j\) the number of unconstrained initial variables in row \(j\). Their sum of true bits among free variables must be \(c-K_j\). If \(c-K_j=0\) or \(F_j\) in every row, this fixes every initial membership bit. Listing the labels in increasing order recovers the only possible tableau. The test requires no hypotheses on any other valid tableau that produces the data.

For recovery without advance shape information, any nonempty rectangle of height at least two has at least one supported label. By Lemma 3.23 the last graph with an edge identifies \(r-1\), and the graph vertices identify \(q\). The last row is exactly the set of heads of forward arrows (those with \(\alpha<\beta\)) at the last boundary by PPS v2 Corollary 3.18. Its cardinality gives \(c\). That inference does not require prior knowledge of any membership bits.

## 3. A true free variable requires three holes

Take an initial variable that remains unconstrained. It cannot leave as the hole bit at a phase end, nor remain in the membership slot of its own label at the start of that label's phase, because either event would constrain it. If a free variable leaves a label slot and enters the hole slot at a switch, that switch must have \(O=1,I=0\). For \(I=1\) would constrain the departing label bit. The free variable must subsequently leave the hole slot at a switch with \(I=1,O=0\), since \(O=1\) would constrain the departing hole bit. While it is in the hole slot there are no intervening vertical events in this row. Call the resulting interval of one phase a passage of the variable. If an unconstrained variable actually has value 1 in the original tableau, the row has a hole at every microstate between the endpoints of each passage.

At the first switch of such a passage the event \(O=1\) leaves a hole in row \(j+1\) at the source of the copy that entered row \(j\). From then on the set of holes strictly below row \(j\) stays nonempty through the rest of the phase: when a hole is filled, an adjacent new hole is created to its right or below, and if it is not filled it stays. At the final switch of the passage the event \(I=1\) requires a hole in row \(j-1\) just beforehand. Therefore at every preceding microstate of this passage there is a hole strictly above row \(j\), as absence of holes from those rows is preserved by all subsequent microsteps of the same phase. Thus between the endpoint switches there are at least three holes, one in row \(j\), one above and one below. The switches are distinct, so this includes the microstate immediately after the first switch.

Every free initial variable has at least one passage. Otherwise it stays in its original label's slot until that phase begins and the start constraint fixes it. The three-hole conclusion therefore excludes every true free variable whenever all microstates have at most two holes. For the stated multiplicity corollary, throughout an active phase all initially present labels other than \(\alpha\) are present. Hence its hole count is bounded by \(rc-(|\operatorname{supp} T|-1)\). Identically no holes occur in an inactive phase.

## 4. A test using the evacuation multiplicities

A free variable starts in a not-yet-processed label slot. In phase \(\alpha\), call a label slot ahead if its numerical label is \(>\alpha\) and behind if its label is \(<\alpha\). Each passage moves forward in the cyclic order of this phase; once a variable is in a behind slot, passages can only take it to other behind slots, both in that phase and in all later phases. A passage from an ahead slot to a behind slot is the only way the variable can move from ahead to behind. Indeed, sitting in the slot \(\alpha\) across the start of its own phase would constrain it, and it cannot stay in a hole slot across a phase boundary. Since every surviving free variable is in a label slot after the last phase, it must make exactly one ahead-to-behind passage. At that passage it is on the hole slot of its row immediately after switching with \(q\) and before switching with \(1\). Call that time the seam of this phase. In phases without both types of label slot no such passage is possible.

Let
\[
J_{\alpha-1}=\operatorname{shape}\!\left((P^{\alpha-1}T)_{\le q-\alpha+1}\right),\qquad
J_{\alpha}=\operatorname{shape}\!\left((P^{\alpha}T)_{\leq q-\alpha}\right).
\]
Here \(P\) is \(K\)-promotion on the fixed alphabet \([q]\) and a subscript restricts to labels at most the subscript. Gromotion uses cyclic names and is conjugate to \(P\) at each round by the order-preserving renaming of its current alphabet. Therefore \(J_{\alpha-1}\) is the original prefix of the current gromotion with names \(\alpha,\ldots,q\). At its seam, this prefix is exactly the cells occupied by \(\alpha+1,\ldots,q\) and the cells containing holes. No later switch changes the positions of any label in that interval. At the next round these labels make the lowest \(q-\alpha\) labels in cyclic order, with shape \(J_\alpha\). Thus the hole set at the seam is exactly \(J_{\alpha-1}\setminus J_{\alpha}\). By [Pechenik, Promotion of increasing tableaux: frames and homomesies, §2.3](https://arxiv.org/pdf/1702.01358#page=5), \(J_{\alpha-1}\) and \(J_\alpha\) are consecutive prefix shapes of \(E(T)\). In particular the number of seam holes is the multiplicity of \(q+1-\alpha\) in \(E(T)\).

A true free variable requires three holes at the seam of its unique ahead-to-behind passage, by §3. Hence when \(E(T)\) has no label of multiplicity at least three, all free bits are zero. More generally, if \(b\) true free variables cross the same seam, their holes are in \(b\) distinct rows. The topmost of these rows requires a hole strictly above it, and the bottommost requires a hole strictly below it. If \(b>0\) the seam therefore has at least \(b+2\) holes. One obtains the data-dependent necessary inequality
\[
\sum_{j=1}^r (c-K_j)\ \le\
\sum_{a=1}^{q}\bigl(\operatorname{mult}_{E(T)}(a)-2\bigr)_+ .
\]
The criterion covers arbitrarily many repeated labels. For each \(r\ge2\) and \(c\ge2\), fill the columns in order with consecutive blocks \(1,\ldots,r\), \(r+1,\ldots,2r\), and so on. Coalesce the consecutive pair \(jr,jr+1\) at any nonempty set of column boundaries, and relabel in increasing order to a packed alphabet. Equal names are incomparable cells (bottom of one column, top of the next), so the resulting \(U\) is increasing with all multiplicities at most two. The \(K\)-evacuation involution in Pechenik Lemma 2.5(a) gives \(T=E(U)\) with \(E(T)=U\). On rectangles \(E\) preserves the total number of distinct labels: by the seam description, label \(q+1-\alpha\) occurs in \(E(T)\) exactly when \(\alpha\) is supported in \(T\), since a nonempty collection of holes in an active phase stays nonempty until the southeast reset. Thus the same number of repeated cells beyond the support occurs in \(T\).

## 5. Source and replay

The [v1 proof](https://arxiv.org/pdf/2508.10969v1) (Theorem 3.23 on that version's numbering) uses a converse from v1 Lemma 3.20 that the authors explicitly retract in v2 Remark 3.22. The example in that remark is reproduced by the checker. PPS v2 Lemma 3.25 and Corollary 3.26 give frame recovery and the nondegenerate width/height-two subcases. Their procedure uses arc implications for frame cells. The update above instead computes constraints for every individual row, including interior rows, and for the stated classes rules out every positive free bit. The December 2025 [Patrias slide deck](https://app.icerm.brown.edu/assets/547/10241/10241_5758_Patrias_121020250900_Slides.pdf#page=45) records the earlier assertion and does not repair the revised conjecture. The [Pechenik research page](https://www.math.uwaterloo.ca/~opecheni/research.htm) still lists the arXiv manuscript. Exact-title and targeted GitHub/Lean searches before claim produced no later solution of the revised contract.

The standard-library companion CORESEARCH_27153_CHECK.py computes the literal gromotion switches and their graphs, checks the same-alphabet one-row witness and the authors' v2 example, and compares the recovered rows to the original rows. Exhaustive packed panels contain 15,224 tableaux, and the fixed seed supplies 20,000 further packed examples. All recovered exactly in these tests. These finite panels are diagnostic for the unrestricted nondegenerate question. They are separate from the theorems.

    python -B -X utf8 CORESEARCH_27153_CHECK.py 3x3x6 3x3x7 3x3x8 3x4x8 3x4x9 3x4x10 3x4x11 4x3x9 4x4x10 R3x10x8000 R4x7x5000 R5x6x4000 R5x9x3000
