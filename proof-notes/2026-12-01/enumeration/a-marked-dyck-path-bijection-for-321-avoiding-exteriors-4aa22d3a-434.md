# A marked Dyck-path bijection for 321-avoiding exteriors

[Research question card](../../../problems/enumeration/a-marked-dyck-path-bijection-for-321-avoiding-exteriors-4aa22d3a-434.md)

## Original problem

Give a direct constructive bijection between ASq(Av_n(321),k) and a specific family of Dyck paths covering k marked points, for every n and k.

Exactly n external and k internal points; the standardized permutation induced by external points avoids 321. The augmented permutation can contain 321. Show the finite all-parameter correspondence, with explicit rules for repeated gap rows or columns.

[Borga–Duchi–Slivken, Almost square permutations are typically square, Ann. IHP 57(4), 1834–1856, DOI 10.1214/20-AIHP1135, arXiv:1910.04813v2 Further Questions (3), physical p. 5; class specified pp. 3–4 and proof §§3,7.](https://arxiv.org/pdf/1910.04813v2#page=5)

## Result

Every $n,k\ge0$, with $n$ exterior points whose standardized permutation avoids $321$ and exactly $k$ internal points. The target is one Dyck path of semilength $2n$ with $k$ marked points strictly in its area, constrained as below. At $n=0$, just the empty object is allowed, at $k=0$.

## Proof and verification

**Scope.** Every \(n,k\ge0\), with \(n\) exterior points whose standardized permutation avoids \(321\) and exactly \(k\) internal points. The target is one Dyck path of semilength \(2n\) with \(k\) marked points strictly in its area, constrained as below. At \(n=0\), just the empty object is allowed, at \(k=0\).

**Original question.** Borga–Duchi–Slivken, *Almost square permutations are typically square*, [Ann. Inst. H. Poincaré Probab. Stat. 57 (2021), 1834–1856](https://doi.org/10.1214/20-AIHP1135), [Further Questions (3), arXiv:1910.04813v2, physical p. 5](https://arxiv.org/pdf/1910.04813v2#page=5). Its class, specified on physical p. 4 and in the proof of Theorem 1.5, imposes avoidance on the exterior, the standardized subpermutation induced by the records. A full permutation containing an internal point contains \(321\) by taking a larger left point and a smaller right point. The question leaves the exact family and coordinates of marked Dyck paths open. The two forced components here give ordinary positive-area cells for all marks. The second component has no independent choices.

The unmarked maximum-profile map is the standard Krattenthaler bijection on \(321\)-avoiders. See [Krattenthaler](https://arxiv.org/abs/math/0002200) and [Callan §7, map \(K\)](https://arxiv.org/abs/0711.2684). In the original Borga–Duchi–Slivken paper, §3 shows that iterated internal insertions preserve records and counts the \(k!\) orders ending at a given permutation; §7 uses BJS and asymptotic one-insertion counts. The construction below gives a path-defined region and simultaneous marks retaining the order within each shared gap.

## 1. The target family

A Dyck path is a north-east path above \(y=x\), from \((0,0)\) to \((m,m)\) for semilength \(m\). Let \(P\) be a Dyck path of semilength \(n\), with \(M_i\) the height of its \(i\)-th east step and \(M_0=0\). Let \(R=(r_1,\dots,r_\ell)\) list the indices where \(M_i>M_{i-1}\) and \(S=(s_1,\dots,s_\ell)\) the corresponding heights \(s_a=M_{r_a}\). Let \(\bar R,\bar S\) be their increasing complements in \([n]\). The second component \(P^\vee\) is specified by its \(j\)-th east height
\[
 M^\vee_j=\max\bigl(r_{\#\{s\in S:s\le j\}},\
                   \bar R_{\#\{s\in\bar S:s\le j\}}\bigr),
\]
with index zero contributing zero. This is the maximum second coordinate over the first \(j\) first coordinates in the swapped rank matchings of \(R,S\) and \(\bar R,\bar S\). The partners of these first \(j\) coordinates are distinct, so \(M^\vee_j\ge j\). The sequence is nondecreasing and ends at \(n\). Define \(Q=P P^\vee\), with the second path translated by \((n,n)\).

For \(1\le i,j\le n-1\), set
\[
 A(i)=\#\{r\in R:r\le i\},\quad B(j)=\#\{s\in S:s\le j\},\quad
 H(i,j)=\min(A(i),B(j))+\min(i-A(i),j-B(j)).
\]
The admissible cells are the pairs \((i,j)\) with
\[
 \max(0,i+j-n)<H(i,j)<\min(i,j).                 \tag{1}
\]
If \(j\ge i\), draw the corresponding cell as the open unit square
\((i-1,i)\times(j,j+1)\) in the first component. If \(j<i\), draw it as
\((n+j-1,n+j)\times(n+i,n+i+1)\) in the second component. These cells are strictly inside the corresponding areas. Indeed \(i-H(i,j)>0\) means some point of the first rank matching or its complement has first coordinate at most \(i\) and second greater than \(j\); hence \(M_i\ge j+1\). Similarly \(j-H(i,j)>0\) gives \(M^\vee_j\ge i+1\). The respective choices \(j\ge i\) and \(i>j\) put the open cells above the diagonal.

Take a set of \(k\) marks inside admissible cells. Let \(m_{ij}\) be its cell counts and set \(r_i^*=\sum_jm_{ij}\), \(s_j^*=\sum_im_{ij}\). In cell \((i,j)\), the two **unfolded fractions** \(\alpha,\beta\) are the horizontal and vertical fractions inside the square in the first component and the vertical and horizontal fractions in the second. For each \(i\), the first unfolded fractions across its cells must be exactly \(1/(r_i^*+1),\ldots,r_i^*/(r_i^*+1)\), once each. For each \(j\), require the same for the second unfolded fractions with \(s_j^*\). The unfolded coordinates of a mark are \((i+\alpha,j+\beta)\). This accommodates multiple marks in the same cell without any extra labels.


## 2. The exterior and its admissible gaps

The maximum profile of a \(321\)-avoider \(\tau\) is \(M_i=\max_{p\le i}\tau(p)\), with records exactly the rank-matched pairs from \(R,S\). Its nonrecords must increase: a decrease among two nonrecords and an earlier larger point before the first would form \(321\). Thus they are the rankwise match of \(\bar R,\bar S\).

Conversely, rank-match \(R,S\) and their complements from a Dyck path. At each nonrecord position \(i\notin R\), every proposed future record value exceeds \(M_i\); all \(i-1\) already used values are at most \(M_i\) by induction. Since \(M_i\ge i\), there is an unused complement value at most \(M_i\), so the least unused complement is also at most \(M_i\). In fact it is less than \(M_i\), which is already used. The prescribed maxima are therefore exactly the records. The two increasing sequences prevent \(321\). In the inverse permutation the \(j\)-th prefix maximum is \(M^\vee_j\).

The southwest quadrant at gap \((i,j)\) contains \(H(i,j)\) exterior points, since within each increasing matching the intersection of two prefixes of lengths \(a,b\) has size \(\min(a,b)\). The other three quadrant counts are \(i-H(i,j),j-H(i,j),n-i-j+H(i,j)\). Condition (1) says exactly that all four are positive. A border gap always has an empty quadrant.

This condition permits simultaneous insertion. Every inserted point has four exterior witnesses and so is internal. Every original point stays a record. For example, any inserted point before an original left-to-right maximum has a higher exterior witness also before that record. This witness is smaller than the record, so the inserted point is smaller too. The other three record types follow by reflecting one or both axes. Conversely, every internal point in an augmented permutation has four exterior witnesses. Use the minima and maxima strictly before and strictly after it. Those witnesses are left or right records of the full permutation.

## 3. Forward and inverse maps

From the prescribed permutation take its standardized exterior \(\tau\), then form \(P\) and \(P^\vee\). For each interior point let \(i,j\) be the number of exterior points to its left and below it. Take the rank \(a\) among all interior points with the same \(i\) by position and the rank \(b\) among those with the same \(j\) by value. Put a mark in the designated cell with unfolded fractions
\[
 \left(a/(r_i^*+1),\,b/(s_j^*+1)\right).
\]
The quadrant condition and rank rules hold by construction.

Conversely, recover the integer plot of \(\tau\) from \(P\), unfold each mark into \((i+\alpha,j+\beta)\), and add these points to the plot. All horizontal coordinates are distinct, as are all vertical coordinates, by the partition into open gaps and the rank rules. Rank the resulting coordinates on each axis to obtain a permutation of length \(n+k\). Section 2 proves that precisely the added points are internal and that the standardized exterior is precisely \(\tau\). Gap indices and the two local ranks survive ranking. This proves that the constructions are mutual inverses for all parameters.

## 4. Exact count and replay

For fixed \(P\) and occupancy \((m_{ij})\) of total mass \(k\) on the admissible cells, the number of fillings is
\[
 \frac{\prod_i r_i^*!\,\prod_j s_j^*!}{\prod_{i,j}m_{ij}!}.
\]
In each position gap partition its ranks into the corresponding cells, and independently partition the ranks in each value gap. Finally biject the two sets of ranks in each cell, restoring one factor \(m_{ij}!\). Summing over admissible occupancies and semilength-\(n\) shapes \(P\) gives an exact count without multiplicity from the order of insertion.

The companion `borga_duchi_slivken_dyck_two_envelopes_check.py` compares full sets against literal permutations through total length \(8\). It also checks the admissible board by direct quadrants, decodes both marked areas with exact rational arithmetic, and verifies the factorial formula for individual occupancies. At \(n=4\) the counts for \(k=0,1,2,3,4\) are \(14,9,18,54,216\); at \(n=5\) they start \(42,86,292,1284\). The theorem uses cells and rank constraints of the stated semilength-\(2n\) path family.
