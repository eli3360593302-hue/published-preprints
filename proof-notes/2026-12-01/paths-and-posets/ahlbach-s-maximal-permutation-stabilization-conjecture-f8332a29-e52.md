# Ahlbach's maximal permutation stabilization conjecture

[Research question card](../../../problems/paths-and-posets/ahlbach-s-maximal-permutation-stabilization-conjecture-f8332a29-e52.md)

## Original problem

For each n>=1, the increasing identity permutation is the only w in S_n for which stab(w)=n.

Use the original skew tableau T(w) with one entry in each row and bottom-to-top reading word w. Stabilization requires every label of the last copy to remain in its actual original row in the rectification of the shifted copies.

[Ahlbach arXiv:1907.00105v2, Conjecture 9.2, PDF p.55, Definition 1.1 and §8 Definition 8.1; thesis counterpart, printed p.180 and PDF p.193](https://arxiv.org/pdf/1907.00105v2#page=55)

## Result

The original entire range $n\ge1$, $w\in S_n$, with the literal row of every last-copy entry as in Ahlbach's Definitions 1.1 and 8.1. The conjecture is true. In addition, a row-prefix formula holds for the specified earlier copy counts below; the exact bottom-row formula holds at every copy count.

## Proof and verification

Original problem: [Connor Ahlbach, Tableau Stabilization and Rectangular Tableaux Fixed by Promotion Powers, arXiv:1907.00105v2, Conjecture 9.2, PDF p.55](https://arxiv.org/pdf/1907.00105v2#page=55); the identical thesis conjecture is [printed p.180, PDF p.193](https://digital.lib.washington.edu/server/api/core/bitstreams/18516a81-41eb-41ca-a876-f92ff2d0fda0/content#page=193). The assertion is that \(12\cdots n\) is the only permutation in \(S_n\) of stabilization index \(n\).

**Scope.** The original entire range \(n\ge1\), \(w\in S_n\), with the literal row of every last-copy entry as in Ahlbach's Definitions 1.1 and 8.1. The conjecture is true. In addition, a row-prefix formula holds for the specified earlier copy counts below; the exact bottom-row formula holds at every copy count.

## 1. Restriction and the eventual upper bound

Write \(c_i=1\) if \(w_i<w_{i+1}\) and \(c_i=0\) otherwise, for \(i\in[n-1]\). Let \(a=\sum_i c_i\). Put \(w_i\) in row \(i\) in bottom-to-top coordinates of the original diagonal skew tableau \(T(w)\). With \(q\) copies, the reading word is, in that order of rows,
\[
 W(q)=(w_1,w_1+n,\ldots,w_1+(q-1)n)\ \cdots\
       (w_n,w_n+n,\ldots,w_n+(q-1)n).
\]
The source's §2 rectification/insertion identity identifies \(P(W(q))\) with the rectification of \(T(w)^{(q)}\). Let \(g_t(q)\) be the sum of the first \(t\) rectified row lengths counted from the top, with zeros added when needed. Use the empty tableau for \(q=0\). No decreasing subsequence uses two entries from one reading row, so the rectification has at most \(n\) rows by Schensted's theorem.

Define
\[
 \Gamma_t=\sum_{j=1}^t\sum_{i=j}^{n+j-t-1}c_i
         =\sum_{i=1}^{n-1}\min(t,i,n-i,n-t)c_i,
 \qquad 1\le t\le n .
\]
The coefficient counts the intervals \([j,n+j-t-1]\) that contain \(i\). Ahlbach Theorem 1.6 with input row length one gives \(g_t(Q)=tQ+\Gamma_t\) for \(Q\ge n-1\). To check this exact interpretation of the theorem, its original per-row correction is the signed sum \(\sum_{i=j}^{n-j}c_i\), using equation (15) for reversed endpoints. In the sum over \(1\le j\le t\), the positive counts at fixed \(i\) give \(\min(t,i,n-i)\), and the reversed-endpoint terms subtract \(\max(0,t-\max(i,n-i))\). Their difference is the coefficient above. This is also the identity of the two sums used in the proof of Ahlbach Lemma 4.2. The source input \(c_i(S)\) of Notation 4.1 is the same bit because the reading rows are singletons.

The subtableau on the first \(qn\) entries of the rectification at \(q+1\) is the rectification at \(q\). This is precisely the restriction used in Ahlbach Definition 3.2 and its equivalence proof. It also follows by inserting and erasing larger entries, since the smaller entries undergo the identical row-insertion steps after erasure. In the new copy, there is one label originating in each actual row. A rectification slide moves a label only up or left. Consequently the \(t\) new labels originating in the first \(t\) rows all finish in those rows, giving \(g_t(q+1)-g_t(q)\ge t\). By summing this inequality up to any \(Q\ge\max(q,n-1)\) and using the exact eventual value,
\[
 g_t(q)\le tq+\Gamma_t
 \quad\text{for every }q\ge0 .
\]
The same reasoning shows that if \(g_t(q)-g_t(q-1)=t\) holds for all \(t\), every last-copy label is in its own row. Any label that rose strictly would increase the last-copy count across the horizontal cut between its initial and final rows. This is the original criterion, rather than a condition merely on the total number of rows.

## 2. A smaller-copy construction for the upper row prefixes

Fix \(1\le t\le n-2\), put \(h=n-t\ge2\), and take \(q\ge t-1+\lceil h/2\rceil\). Index the grid by reading rows \(i\) from bottom to top and by copy columns \(1,\ldots,q\). Cell \((i,x)\) contains \(w_i+(x-1)n\). We construct \(t\) disjoint increasing subsequences in \(W(q)\).

Start path \(j\) in row \(j\), for \(1\le j\le t\), and have it end in row \(j+h\). Prescribe a common finite sequence of moves totaling \(h\) in the vertical direction, using \(\lfloor h/2\rfloor\) moves of size two and, if \(h\) is odd, one move of size one. Path \(j\) starts this move sequence in column \(t+1-j\), makes its successive moves in successive columns, and stays in a single row in each column before and afterward. Each move uses the inclusive interval of rows from the old to the new position, after which the path advances one column. At most \(t-1+\lceil h/2\rceil\) columns are needed.

The intervals of distinct paths are disjoint within every column. For adjacent paths \(j,j+1\), the upper path starts one column earlier and hence has already performed, before entering the column, all the moves that the lower path will perform through that column, with the evident clipping at either end. Its starting row is therefore at least one higher than the lower path's ending row. This proves disjointness, including the initial waiting and terminal columns.

Each interval consists of one, two, or three successive rows. From it choose an increasing subsequence of length at least one plus the number of ascents of \(w\) along the internal edges of that interval. This is immediate for a singleton or a pair. For three symbols, both ascents give three increasing symbols, a single ascent gives an increasing pair, and zero ascents still leave a singleton. Thus a two-row move can use one column in place of two separate columns without losing the stated ascent contribution. The chosen entries, read successively within each column and then across columns, are a subsequence of the original word. Reading row indices never decrease along the path, and within a row the copy indices strictly increase. Values increase between columns because every value in a higher-index column exceeds every value in any earlier one.

Path \(j\) crosses exactly the edges \(j,j+1,\ldots,j+h-1\) once each. Summing the lengths of all chosen disjoint sequences gives at least \(tq+\Gamma_t\). Greene's theorem gives the matching lower bound on \(g_t(q)\). Together with Section 1 this proves
\[
 g_t(q)=tq+\Gamma_t
 \qquad\bigl(1\le t\le n-2,\quad q\ge t-1+\lceil(n-t)/2\rceil\bigr).
\]
In particular \(q=n-2\) meets the bound for every such \(t\).

## 3. An exact formula for the remaining bottom row

For all \(q\ge0\), the \(n\)-th rectified row has length
\[
 \lambda_n(q)=(q-a)_+ .
\]
An \(n\)-term decreasing subsequence of \(W(q)\) must use one entry of each reading row, in that order. Its copy indices \(x_1,\ldots,x_n\) are weakly decreasing with an extra drop of at least one at every ascent, namely \(x_{i+1}\le x_i-c_i\). Conversely these inequalities suffice for the labels to strictly decrease. Hence the first copy index \(x_1\) must belong to \(\{a+1,\ldots,q\}\). Disjoint subsequences cannot have the same \(x_1\) because the entry of the first row at that index is unique. All such possible choices are simultaneously realizable by the \(q-a\) sequences with
\[
 x_i=x_1-\sum_{l<i}c_l .
\]
Distinct starting indices give different \(x_i\) at every row, so the subsequences are disjoint. If \(q\le a\) there are none. By the conjugate form of Greene's theorem, the maximum number of disjoint \(n\)-term decreasing subsequences equals the number of columns of the insertion tableau of height \(n\). Indeed no single decreasing subsequence is longer than \(n\), and the sum of the first \(s\) column lengths is \(sn\) exactly when the first \(s\) columns all have this height. This number is the \(n\)-th row length. The empty \(q=0\) case follows directly as well.

It follows that \(g_{n-1}(q)=(n-1)q+a\) whenever \(q\ge a\), consistent with \(\Gamma_{n-1}=a\). Also \(g_n(q)=nq\).

## 4. Return to the original stable-copy condition

For a nonidentity permutation \(w\), at least one adjacent pair is decreasing, so \(a\le n-2\). At \(q=n-2\), Section 2 gives the eventual formula for every \(t\le n-2\), and Section 3 gives it at \(t=n-1,n\). At \(q=n-1\) Ahlbach's theorem already gives the same formulas with \(q\) incremented by one. Therefore \(g_t(n-1)-g_t(n-2)=t\) for every \(t\), and the actual last-copy labels satisfy the original stabilization condition by Section 1. This proves \(\operatorname{stab}(w)\le n-1\). For \(n=2\) the first group of prefixes is empty and the bottom-row formula still applies at \(q=0\); equivalently, the only nonidentity permutation is the reverse permutation and has index one.

For the identity, \(a=n-1\). If \(q<n\), the exact bottom-row length is zero, so the bottom label of the last copy cannot stay in its prescribed row and stabilization has not occurred. Ahlbach Theorem 1.4 gives stabilization at \(n\). If \(n=1\), the single-cell tableau immediately stabilizes. Hence the identity is the unique permutation with stabilization index \(n\), as conjectured.

## 5. Reproduction and prior scope

CORESEARCH_27241_CHECK.py compares the explicit row-prefix and bottom-row formulas with ordinary row insertion on the literal word for every permutation through \(n=8\); it also compares actual last-copy rows with an independently implemented inward-sliding rectification on the shifted skew grid through \(n=5\). It constructs the accelerated subsequence family directly at the claimed threshold for each prefix, with label disjointness and both order comparisons asserted.

The source already proves the \(n\) upper bound, the identity example, a lower bound from ascents (Lemma 8.4), and the eventual row vector (Theorem 1.6). The later [Ahlbach–David–Oh–Wu paper, arXiv:2009.02644v2, Theorem 1.0.4](https://arxiv.org/pdf/2009.02644v2) proves an upper bound by the row count for the larger weakly decreasing row-length class, and its Open Problem 4.0.4 still asks for a direct formula for the entire permutation statistic without rectification or Greene. We use Greene here and make no claim to that latter problem. The increments added here are the accelerated path schedule and its exact prefix range, the all-copy bottom-row formula with simultaneous sharp packing, and the stringent original equality classification. The [author's Texas State publication list](https://faculty.txst.edu/profile/2179486/activity/scholarly-creative), relevant arXiv and venue sources, and same-contract public searches including GitHub/Lean were checked. No matching result was found. The original constant-row bound and the 2022 successor's broader row upper bound are kept separate from the equality result.
