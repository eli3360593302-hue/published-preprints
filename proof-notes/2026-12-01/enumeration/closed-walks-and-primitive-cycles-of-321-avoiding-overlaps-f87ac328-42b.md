# Closed walks and primitive cycles of 321-avoiding overlaps

[Research question card](../../../problems/enumeration/closed-walks-and-primitive-cycles-of-321-avoiding-overlaps-f87ac328-42b.md)

## Original problem

Determine the number of closed walks of length d and equivalently primitive d-cycles in the graph G(n,321) of overlapping 321-avoiding permutations.

Vertices are Av_n(321). Each Av_{n+1}(321) word gives a separate directed edge from its standardized length-n prefix to standardized length-n suffix; parallel edges distinct. A closed walk is rooted through its edge-list start, and primitive cycle means exactly d distinct rotations, not simple distinct vertices. Give the original regime n>=d and specify any full n,d extension.

[Ehrenborg–Kitaev–Steingrímsson, Number of cycles in the graph of 312-avoiding permutations, JCTA129 (2015), arXiv:1310.1520v2 Question 8.2 physical p15, definitions §5 and preceding comparison in §1.](https://arxiv.org/pdf/1310.1520v2#page=15)

## Result

**Result.** Formula (2) below gives an exact calculation for all $n,d\ge1$, directly from $d$-periodic binary comparisons and without constructing the permutation overlap graph. When $n>d$, the much smaller explicit sum (5) applies. In particular, if $W(n,d)$ counts the closed walks, then for $n>d\ge2$,

$$
W(n+d,d)-W(n,d)=d\binom{2d-2}{d-2}.
 \tag{1}
$$

This specifies exact affine growth on every residue class of $n$ in that range. The primitive-cycle count follows by divisor inversion.

## Proof and verification

**Original scope.** Richard Ehrenborg, Sergey Kitaev and Einar Steingrímsson, [Number of cycles in the graph of 312-avoiding permutations, arXiv:1310.1520v2, Question 8.2](https://arxiv.org/pdf/1310.1520v2#page=15), ask to determine the closed-walk and primitive-cycle counts for $G(n,321)$. In their [§5 definition](https://arxiv.org/pdf/1310.1520v2#page=8), a vertex is a $321$-avoiding permutation of length $n$. Each $321$-avoider of length $n+1$ is a separate edge, from the standardized length-$n$ prefix to the standardized length-$n$ suffix. The walks are ordered edge lists with their starting position, and a primitive cycle of length $d$ is a rotation orbit with $d$ elements. In particular the parallel edges are retained.

**Result.** Formula (2) below gives an exact calculation for all $n,d\ge1$, directly from $d$-periodic binary comparisons and without constructing the permutation overlap graph. When $n>d$, the much smaller explicit sum (5) applies. In particular, if $W(n,d)$ counts the closed walks, then for $n>d\ge2$,
\[
 W(n+d,d)-W(n,d)=d\binom{2d-2}{d-2}.
 \tag{1}
\]
This specifies exact affine growth on every residue class of $n$ in that range. The primitive-cycle count follows by divisor inversion.

## 1. A finite count by comparison span

Repeat the ordered edge labels of a closed walk every $d$ positions. An edge at position $i$ orders the positions $i,i+1,\ldots,i+n$. Along successive edges the comparisons in their shared length-$n$ interval must agree. Thus for each $1\le a\le n$ the inversion status of the pair $i,i+a$ is uniquely defined, independent of the window containing both. It depends only on the residue $i\bmod d$. Let $M_a$ be the set of residues at which this status is an inversion.

Consider a triple $i,i+a,i+a+b$ with $a,b\ge1$, $a+b\le n$. Write $A,B,C$ for the inversion bits on its first two consecutive comparisons and on its longest comparison. Precisely the five allowed orders, all transitive and different from $321$, satisfy $A+B\le1$ and $C\le A+B$. These tests are both necessary and sufficient, including in the entire windows. Indeed, the pairwise choices give a tournament on each length-$n+1$ interval, and any directed cycle in a tournament has a directed triangle. The tests rule out those triangles and explicitly exclude $321$. Each window therefore has a unique standardization, and adjacent windows share comparisons exactly. This recovers the labeled edges of the original walk, including the first-versus-last comparison that can distinguish parallel edges. Reading the windows beginning at residues $0,\ldots,d-1$ gives the inverse of the construction.

Here is the recurrence implementing the tests. For a mask $M\subseteq\mathbb Z/d\mathbb Z$, write $M-a=\{i:i+a\in M\}$. Given all masks through span $k-1$, discard the state if any $M_a\cap(M_{k-a}-a)$ is nonempty for $1\le a<k$. Otherwise form
\[
 B_k=\bigcap_{a=1}^{k-1}\bigl(M_a\cup(M_{k-a}-a)\bigr),
 \qquad
 M_k\ \text{ranges over all subsets of }B_k.
 \tag{2}
\]
Start at $k=1$ with the empty list and full $B_1=\mathbb Z/d\mathbb Z$. On the final step $k=n$ each remaining state contributes $2^{|B_n|}$. Their sum is $W(n,d)$. The transfer is indexed by spans, not permutations. It works also when $d\ge n$, or when several of the positions in a triple have the same residue. In particular, $W(1,d)=2^d$. No assertion about global avoidance is used for (2).

## 2. When the window exceeds the period, local inversions separate into two increasing tracks

An arrow $i\to j$ denotes a local inversion, with $i<j$ and $j-i\le n$. Suppose $n>d$. We show that two arrows cannot meet head-to-tail anywhere on the integer line, even when the combined span exceeds $n$.

Otherwise choose a path $i\to j\to k$ of minimum span $s=k-i$. The local $321$ condition gives $s>n\ge d+1$. Inside $i<q<j$, the value order must put $q$ below $j$, since otherwise $q\to j\to k$ is a shorter path. Inside $j<q<k$, it must put $q$ above $j$, since otherwise $i\to j\to q$ is shorter. These comparisons and each transitivity inference in the respective left or right interval are available locally, since $j-i,k-j\le n$.

It follows that $i\to i+1$, either as the first arrow if $i+1=j$, or by transitivity in the left interval. Periodicity gives $i+d\to i+d+1$. Its two positions are strictly between $i$ and $k$ because $s\ge d+2$. If they lie strictly to the left of $j$, both are below $j$ and the pair with $i$ gives a shorter descending path, within the left interval. If both lie strictly to the right, both are above $j$ and the pair with $k$ gives a shorter path within the right interval. If one is $j$, the required comparison with the other contradicts the indicated local ordering around $j$. Adjacency precludes every other case. This contradiction proves the assertion.

Define $\mathcal U$ as the set of residues issuing at least one inversion, and $\mathcal L$ as its complement. Every inversion goes from $\mathcal U$ to $\mathcal L$. The first track is therefore increasing in all local comparisons, as is the second. A negative self-comparison $i\to i+d$ would yield a two-arrow path by periodicity, so it is impossible. A residue of $\mathcal L$ can be neutral. Keeping those residues in $\mathcal L$ gives the unique track assignment, with no extra choice of coloring. There is one all-increasing walk when $\mathcal U$ is empty, and if $\mathcal U$ is nonempty then both tracks are nonempty.

The strict boundary $n>d$ matters. For $n=d=2$, the edge list $(312,132)$ is a closed walk, with the residue $0$ emitting an inversion towards its own next occurrence. The separate span transfer handles this diagonal case.

## 3. Exact cutoff count within the two-track regime

Fix a nonempty proper choice $\mathcal U\subset\{0,\ldots,d-1\}$, with representatives $i_1<\cdots<i_p$. Put $q=d-p=|\mathcal L|$. Number the $\mathcal L$ positions along the whole line with consecutive integer ranks, with the last such rank at or before $t$ denoted by
\[
 c(t)=q\left\lfloor t/d\right\rfloor+
 \#\{j\in\mathcal L:0\le j\le t\bmod d\}.
\]
In particular, $c(t+d)=c(t)+q$.

For $i$ on the first track, the visible future positions on the second track that are below $i$ in value form an initial segment of the future $\mathcal L$ positions up to $i+n$. Their internal order is increasing. Let $h_i$ be the rank of the last member of that segment. It exists since the first track is the set of inversion sources. Exactly the following restrictions hold:
\[
 c(i)+1\le h_i\le c(i+n),\qquad
 h_{i+d}=h_i+q,\qquad
 h_i\le h_{i'}\quad\text{for successive }i<i'\text{ in }\mathcal U.
 \tag{3}
\]
For the last inequality, if $h_i>h_{i'}$, take the $\mathcal L$ position $j$ of rank $h_i$. It lies after $i'$ by the lower bound on $h_{i'}$, and $j-i\le n$. In that window, $i$ is below $i'$ in value, $i$ is above $j$, and $i'$ is below $j$. This contradicts transitivity.

Conversely assign the $\mathcal L$ positions their integer ranks as values, and put each $\mathcal U$ position $i$ strictly between the values $h_i$ and $h_i+1$. Make distinct insertions into each such open interval in increasing index order. There are only finitely many per interval, by the periodic drift $q\ge1$. Both tracks now increase on the whole line, so the resulting sequence globally avoids $321$. An earlier $\mathcal L$ position lies below a later $\mathcal U$ position by the first inequality of (3). For a visible later $\mathcal L$ position the inequality with $i$ is exactly the specified cutoff test. The upper and lower bounds guarantee each cutoff is decoded from local comparisons, rather than guessed from an invisible part of the infinite sequence. This proves the bijection with (3).

Let $(r_1,\ldots,r_p)$ be all weak compositions of $q$ into $p$ parts, and put $T_1=0$, $T_j=r_1+\cdots+r_{j-1}$ for $j>1$. The $r_j$ are the successive increases in the cutoffs of the first track, including its period boundary. Write
\[
 B=\max_j\{c(i_j)-T_j\},\qquad
 A=\min_j\{c(i_j+n)-T_j\}.
 \tag{4}
\]
The possible initial cutoff values are $B+1,\ldots,A$, of cardinality $A-B$. This difference is nonnegative. In fact $c(i_j)-T_j$ has range at most $q$: over any two ordered indices, both the $c$ difference and the $T$ difference are in $[0,q]$. Since $n\ge d$, each upper bound in (4) is at least the corresponding value $c(i_j)-T_j+q$. Hence
\[
 \boxed{\;
 W(n,d)
 =1+\sum_{\varnothing\ne\mathcal U\subsetneq\{0,\ldots,d-1\}}
     \ \sum_{\substack{r_1+\cdots+r_p=q\\r_j\ge0}} (A-B),\quad n>d.
 \;}
 \tag{5}
\]
The sum is effective with at most $\binom{2d-1}{d}-1$ cutoff terms, by summing $\binom{d}{p}\binom{d-1}{p-1}$ over $1\le p<d$. The cost of evaluating one term is polynomial in $d$ and in the bit length of $n$, using the formula for $c$.

Replacing $n$ by $n+d$ adds $q$ to every $A$ and leaves $B$ unchanged. Thus the difference in (1) is
\[
 \sum_{p=1}^{d-1}\binom{d}{p}(d-p)\binom{d-1}{p-1}
   = d\binom{2d-2}{d-2}
\]
by Vandermonde's identity. When $d=1$ and $n>1$, (5) gives $W(n,1)=1$ and the difference is zero.

## 4. Primitive cycles and replay

If $P(n,d)$ is the number of rotation orbits of size exactly $d$, then
\[
 W(n,d)=\sum_{e\mid d}eP(n,e),
 \qquad
 P(n,d)=\frac1d\sum_{e\mid d}\mu(d/e)W(n,e).
\]
An $e$-periodic edge word contributes $e$ distinct choices of rooted edge list after repetition to length $d$. This is the original equivalence and avoids imposing distinct vertices. For instance, $(W(1,d))_{d\ge1}$ begins $2,4,8,\ldots$, and $(W(n,n))_{n\ge1}$ begins $2,9,40,173,726,2980,12062$.

The companion *eks_q82_321_overlap_closed_walks_check.py* checks the span transfer against literal labeled overlap multigraphs through $n,d\le7$. It checks (5) against the independently evaluated span transfer for every $d<n\le3d$ through $d=7$, and the exact slope through $d=8$. The algorithm works directly with the original local orders, as do the periodic sequences of the source's 312 analysis. The two-track theorem above is what makes the narrower explicit formula possible for 321. It does not use a global affine normalization. The closest affine results count a different object, namely globally 321-avoiding affine permutations. [Biagioli, Jouhet and Nadeau, 321-avoiding affine permutations and their many heaps](https://arxiv.org/abs/1710.03568). Source and directed searches located no prior exact formula for the original local-window closed walks.
