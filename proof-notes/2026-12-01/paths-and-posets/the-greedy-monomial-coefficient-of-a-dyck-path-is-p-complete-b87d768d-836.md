# The greedy monomial coefficient of a Dyck path is #P-complete

[Research question card](../../../problems/paths-and-posets/the-greedy-monomial-coefficient-of-a-dyck-path-is-p-complete-b87d768d-836.md)

## Original problem

Determine the exact counting complexity of the leading monomial coefficient [m_{lambda^gr(d)}] X_{G(d)} for an arbitrary Dyck path d, in particular whether this function of d is #P-complete.

The input is the Dyck path or its equivalently encoded ordered natural unit interval graph. Use exactly the deterministic first-fit weight lambda^gr(d), with the natural vertex order prescribed in the source. Coefficients are at q=1, with a fixed labeled-color multiplicity vector. The first question about arbitrary alpha and the co-bipartite #P-hardness result over general bipartite complements have broader input conditions.

[Remark 7.13 second question, page 24 of arXiv:2201.07333v4; Definition 4.5 and Proposition 4.6 prescribe the greedy weight, Lemma 4.11 proves dominance](https://arxiv.org/pdf/2201.07333v4#page=24)

## Result

For every finite Dyck path $d$, let $G(d)$ be the naturally ordered indifference graph of $d$, and let $\lambda^{\rm gr}(d)$ be the color multiplicity partition of the first-fit coloring in that order. Computing $[m_{\lambda^{\rm gr}(d)}]X_{G(d)}$ is #P-complete under polynomial-time metric counting reductions. In particular, the hardness reduction needs one greedy-coefficient query followed by polynomial-time exact integer postprocessing. This answers the second question in [Matherne–Morales–Selover, Selecta Mathematica 30 (2024), Remark 7.13](https://doi.org/10.1007/s00029-024-00928-4), with the same wording and the greedy coloring in [arXiv:2201.07333v4, §4.1 and Remark 7.13](https://arxiv.org/pdf/2201.07333v4#page=24).

## Proof and verification

**Scope.** For every finite Dyck path \(d\), let \(G(d)\) be the naturally ordered indifference graph of \(d\), and let \(\lambda^{\rm gr}(d)\) be the color multiplicity partition of the first-fit coloring in that order. Computing \([m_{\lambda^{\rm gr}(d)}]X_{G(d)}\) is #P-complete under polynomial-time metric counting reductions. In particular, the hardness reduction needs one greedy-coefficient query followed by polynomial-time exact integer postprocessing. This answers the second question in [Matherne–Morales–Selover, Selecta Mathematica 30 (2024), Remark 7.13](https://doi.org/10.1007/s00029-024-00928-4), with the same wording and the greedy coloring in [arXiv:2201.07333v4, §4.1 and Remark 7.13](https://arxiv.org/pdf/2201.07333v4#page=24).

The target is the coefficient of the single labeled-color monomial \(x_1^{\lambda_1^{\rm gr}}\cdots x_s^{\lambda_s^{\rm gr}}\), equal to the indicated monomial symmetric coefficient. A nondeterministic machine computes first-fit and its required multiplicities in polynomial time, guesses exactly one fixed-length binary encoding of the color of every vertex, and checks adjacencies and these multiplicities. Each accepted path is one proper coloring, so the function belongs to #P. The empty graph contributes the constant \(1\).

## 1. From an adjacent-transposition word to a Dyck path

Write permutations in one-line notation and multiply by \(s_i\) on the right to exchange positions \(i,i+1\). For a word \(W\) in the generators of \(S_K\), denote by \(\delta(W)\) its Demazure product: starting at the identity apply the next generator just when Coxeter length increases. The standard subword property says that \(\delta(W)\) is the maximum in strong Bruhat order of all ordinary group products of position subwords of \(W\). See, for example, [Jahn–Stump, equation (2.6)](https://doi.org/10.1007/s00209-023-03267-w).

We construct a word of arrivals and expirations in a first-in-first-out queue. A new vertex is joined to every vertex currently in the queue and is then appended. An expiration removes the oldest vertex. If the vertex with arrival index \(u\) expires after \(h(u)\) vertices have arrived, its later neighbors are exactly \(u+1,\ldots,h(u)\). At the end expire all remaining vertices. First-in-first-out expiration makes \(h\) weakly increasing, with \(u\le h(u)\le N\), so the construction gives an ordered indifference graph and hence a Dyck path. The ordered events suffice to produce \(h\).

There are \(k=K+1\) live colors at full capacity. Color 1 is a sentinel kept at the end of the queue during all swaps. We construct the graph in the following arrival blocks. Each block is a clique, because none of its new vertices expires until the block ends.

1. Grow from capacity 0 to \(k\). To grow from \(\ell-1\) to \(\ell\), append a new vertex before any expiration. Then refresh each of the \(\ell-1\) old slots, one at a time, by expiring one vertex and appending one. This yields a block of size \(\ell\). Under first-fit it introduces color \(\ell\) and refreshes the old colors in their queue order. At the end of the growth blocks the queue is \(k,k-1,\ldots,1\).
2. For each letter \(s_i\) of \(W\), with \(1\le i<K\), refresh \(i-1\) slots one at a time, expire two and append two, then refresh the \(k-i-1\) remaining old slots one at a time. This block has \(k\) vertices. If all its colors lie in \([k]\), every single refresh is forced, and the two middle vertices are colored by the two expired colors in either order. At the block boundary this is exactly the choice to retain the pair at positions \(i,i+1\) or exchange it. The sentinel remains last. First-fit puts the middle pair into increasing order.
3. Let \(p^*_\ell\) be the position of \(\ell\) in the greedy queue after all labels strictly greater than \(\ell\) have been deleted. These positions are computed from the greedy queue at the end of step 2. At capacity \(\ell=k,k-1,\ldots,2\), refresh \(p^*_\ell-1\) old slots singly, expire two and append one, and refresh the remaining \(\ell-p^*_\ell-1\) old slots singly. This produces a block of size \(\ell-1\) and reduces capacity by one. The sentinel is last in the greedy queue, so \(p^*_\ell<\ell\) and both positions of the double expiration exist.

The greedy coloring of every block of size \(b\) uses precisely the colors \(1,\ldots,b\). This is immediate in the growth and full-capacity blocks. In each shrinking block, the double expiration has freed colors \(\ell\) and some smaller color along the greedy route. First-fit reuses the smaller one, so the current largest color disappears and the surviving colors have the same queue order with that color deleted. Thus the greedy multiplicity of color \(c\) is the number of blocks of size at least \(c\).

For any proper coloring with precisely these labeled multiplicities, each block must use its prescribed palette. Indeed for any \(t\), the total usage of colors in \([t]\) is the sum over blocks of \(\min(t,b)\), which is the sum of their individual upper bounds because they are cliques. Equality holds in every block for every \(t\). In particular the first \(b\) colors are exactly the palette of a size-\(b\) block. Conversely these palettes yield the greedy multiplicity vector. Hence in any counted coloring the growth is forced, and the full-capacity portion is in bijection with masks of optional swaps along \(W\). At a shrinking stage the palette is achievable exactly when the current largest color \(\ell\) lies at one of the two designated positions \(p^*_\ell,p^*_\ell+1\). In that case the stage is forced and its new queue is the previous order with \(\ell\) deleted. All of these claims also follow directly by following one-at-a-time and two-at-a-time expirations using the active palettes.

It remains to identify the accepted masks. For a permutation \(u\) on \([k]\), let \(p_\ell(u)\) be the position of \(\ell\) with all larger letters deleted. If \(p_\ell(u)\ge p_\ell(v)\) for every \(\ell\), then \(u\le v\) in Bruhat order. To see this, build each permutation by inserting its labels from smallest to largest. Inserting the new largest into a fixed position is order-preserving, by the Bruhat criterion that the number of letters above any threshold in any prefix is smaller on the lower permutation. Moving the largest to the right within the same smaller permutation removes inversions and moves downward in this criterion. Induction establishes the claim.

Starting from the descending queue on the \(K\) non-sentinel labels, the greedy swaps send it to the product of that descending queue and \(\delta(W)\). At each step, length for the descending-queue product is complementary to length for the corresponding product from the identity, and the greedy adjacent comparison is exactly Demazure multiplication in the latter. Complementing the \(K\) values reverses Bruhat order, as is visible in the same prefix-rank criterion. Thus every reachable queue on the \(K\) labels is weakly above the greedy queue. Appending the fixed sentinel as the smallest label leaves that comparison intact. On the other hand, acceptance by the shrinking stages forces \(p_\ell(u)\ge p^*_\ell\) for all \(\ell\), so any accepted queue is below or equal to the greedy one. It follows that precisely the masks with ordinary product \(\delta(W)\) qualify, with one complete coloring per mask. The constructed graph has \(k^2+k|W|\) vertices. We have shown a parsimonious polynomial reduction
\[
W\longmapsto d(W),\qquad
[m_{\lambda^{\rm gr}(d(W))}]X_{G(d(W))}
\;=\;\#\{J\subseteq[|W|] : \Pi W_J=\delta(W)\}.
\tag{1}
\]

## 2. A gate with different multiplicities for its two outcomes

We next show how one call to (1) can recover all coefficients of a two-variable polynomial of switch counts. At a single requested adjacent swap of two data positions, introduce a fresh marker whose value is smaller than all data values, to the left of the data. Move that marker to the specified pair by successive adjacent transpositions moving it to the right. On the three consecutive positions now occupied by the marker followed by the two data values, apply the four-letter word \(s_1s_2s_1s_2\) in relative coordinates. Then move the marker right through the remaining data positions until it is immediately after all data.

The markers can be supplied using a single word on the enlarged set of positions. Keep unused markers as a left prefix and retired markers as a right suffix. At each successive gadget the rightmost unused marker moves to the slot immediately before the already retired suffix. No later gate touches its retirement slot. In the Demazure traversal all its preliminary and final moves happen, since the marker is smaller than every data letter. On the three positions the Demazure traversal moves the marker to the last position and the data pair into decreasing order.

Any ordinary subword reaching that overall Demazure output must retire every marker in its designated slot, by the end of its gadget. None of the initial sweep letters can be omitted along an accepting mask: after the first omission the remaining sweep and all internal and final gates are strictly to that marker's right. The final sweep is forced for the same reason once the marker has reached the last relative position. If it has failed to reach that position by the end of the internal word, the whole final sweep is strictly to its right. This establishes the forced wiring in every word accepted at the full output, with no assumption about the ordering of the actual data values along that mask.

Writing \(a\) for the marker and \(x,y\) for the actual ordered pair at entry, the internal word has exactly three masks taking \(axy\) to \(xya\), and exactly two masks taking \(axy\) to \(yxa\). Number the four switches by their positions. The masks for \(xya\) are \(\{1,2\},\{1,4\},\{3,4\}\); those for \(yxa\) are \(\{1,2,3\},\{2,3,4\}\). These lists follow by applying the two elementary transpositions to the three slots; all other masks leave \(a\) at one of the first two positions. Thus the operator after requiring marker retirement is \(3\,{\rm Id}+2s_i\) on the data.

For a parameter \(\ell\ge1\), perform \(\ell\) repetitions of this gadget with fresh markers, repeating the same adjacent data positions. Its operator is
\[
(3\,{\rm Id}+2s_i)^\ell=A_\ell\,{\rm Id}+(A_\ell-1)s_i,\qquad
A_\ell=\frac{5^\ell+1}{2}.
\tag{2}
\]
Indeed the \(+1,-1\) eigenspaces of \(s_i\) have scalar factors \(5^\ell,1\). This can also be verified by multiplying in \(\mathbb Z[s_i]/(s_i^2-1)\). Repetition preserves the Demazure action on the data because comparing a pair into decreasing order is idempotent. Consequently the largest ordinary product of the enlarged word has the same sequence of retired markers in their slots and the same final data permutation as \(\delta(W)\) for the original word. The relevant counts for the enlarged word are the matrix elements of the operators in (2) with final data state \(\delta(W)\).

Divide the \(m\) positions of a data word \(W\) into two categories \(E,F\) of sizes \(d_x,d_y\), respectively. Set
\[
P(x,y)=\!\sum_{\Pi W_J=\delta(W)} x^{|J\cap E|}y^{|J\cap F|}.
\]
Use \(\ell_x\) repetitions for every category-\(E\) letter and \(\ell_y\) for every category-\(F\) letter. Equations (1) and (2) give, from one greedy-coefficient query on the enlarged word, the integer
\[
Q=A^{d_x}B^{d_y}P(1-1/A,1-1/B),\quad
A=A_{\ell_x},\ B=A_{\ell_y}. \tag{3}
\]
Let \(c_{ij}\) be the integer coefficients of \(P(1-u,1-v)\). There are at most \(2^m\) masks, and each mask contributes a product of binomial coefficients bounded in absolute value by \(2^m\). Hence \(|c_{ij}|\le2^{2m}\). Choose \(\ell_x=2m+2\) and \(\ell_y=d_x\ell_x+2m+5\). Then \(A>2^{2m+1}\), so its balanced integer digits can store each \(c_{ij}\). Moreover \(E_j=\sum_i c_{ij} A^{d_x-i}\) satisfies \(|E_j|<2^{2m+1}A^{d_x}<B/2\). The last bound follows from \(A<5^{\ell_x}\) and the specified \(\ell_y\). Thus \(Q=\sum_j E_jB^{d_y-j}\) has balanced base-\(B\) digits \(E_j\), and each \(E_j\) has balanced base-\(A\) digits \(c_{ij}\). Recover them by repeating division with the unique remainder in \((-B/2,B/2)\) or \((-A/2,A/2)\); the stated bounds preclude ties even if a radix is even. Substituting \(u=1-x,v=1-y\) then recovers \(P(x,y)\) by a binomial transform. The chosen repetition exponents are \(O(m^2)\), the new word and all queue sizes are polynomial, and all exact integer computations have polynomial bit length. Thus (3) is a single-query polynomial-time decoding of the whole polynomial.

## 3. Permanent as one coefficient of the switch polynomial

Take a zero-one \(n\)-by-\(n\) matrix \(M\) and use three disjoint groups of data positions \(R=(r_1,\ldots,r_n), C=(c_1,\ldots,c_n), S=(s_1,\ldots,s_n)\). First consider optional transpositions, allowing nonadjacent positions. Use three successive stages:

1. Offer every \(r_i\leftrightarrow c_j\) with \(M_{ij}=1\) once.
2. Offer all \(c_j\leftrightarrow s_i\) once.
3. Offer all \(r_i\leftrightarrow c_j\) once.

The order within each stage is fixed arbitrarily. Require the final permutation \(\pi=\prod_{i=1}^n(r_i\,s_i)\) and exactly \(3n\) selected transpositions in total. To reach \(\pi\), every label originally in \(R\) must be in \(C\) after stage 1, because stage 2 is the only opportunity to enter \(S\) and it does not involve any \(R\) position. Therefore stages 1 and 2 each need at least \(n\) swaps. The labels originally in \(S\) must finally be in \(R\), which they can first enter in stage 3, requiring at least \(n\) swaps there as well. Thus every stage uses exactly \(n\).

Every selected swap in stage 1 must move a new original \(R\) label out of \(R\) and no original \(R\) label back in. It follows that the chosen edges constitute a perfect matching from the row positions to column positions of \(M\). In detail, once an \(R\) position contains a \(C\) label it cannot provide a second original \(R\) label to a swap, and once a \(C\) position contains an \(R\) label any further swap involving it would move that label back into \(R\). Write the resulting matching as \(i\mapsto j_i\). Stage 2 must then choose exactly \(c_{j_i}\leftrightarrow s_i\) for all \(i\) to put original \(r_i\) into \(s_i\). At this point \(c_{j_i}\) carries original \(s_i\), which forces exactly \(r_i\leftrightarrow c_{j_i}\) in stage 3. This also returns original \(c_{j_i}\) to its own position. Conversely these three choices for any perfect matching give \(\pi\) after exactly \(3n\) swaps. Each chosen matching is a set of disjoint transpositions within a stage, so there is one mask per perfect matching.

To implement this with adjacent generators, replace each offered transposition \((i,j)\), \(i<j\), by
\[
(s_i\cdots s_{j-2})\,s_{j-1}\,(s_{j-2}\cdots s_i).
\tag{4}
\]
The two conjugating words are empty when \(j=i+1\). Give the central letter category \(E\) and every letter of its prescribed conjugation category \(F\). Extracting the highest possible \(F\)-degree forces all those conjugations, while the central bit realizes the choice of identity or the offered swap. After these three expanded stages append a reduced word for \(\pi^{-1}w_0\), with all its letters also in category \(F\), where \(w_0\) is the longest element on the \(3n\) data positions. This word is computable by sorting. Its full selection sends the desired earlier product \(\pi\) to \(w_0\).

First check in polynomial time whether \(M\) has any perfect matching. If it has none, use the empty Dyck path as the metric query and have the decoder return 0 independently of its answer. If it has one, the mask just described, with all conjugations and the suffix selected, proves that \(w_0\) is a subword product of the full adjacent word \(W\). Hence \(\delta(W)=w_0\). In the polynomial \(P\) of §2, the coefficient of \(x^{3n}y^{d_y}\) now counts precisely the three-stage masks above: every forced letter is present and the full suffix requires ordinary product \(\pi\) before it. That coefficient is \(\operatorname{per}(M)\).

The word has polynomial length \(m\) since there are at most \(3n^2\) offered transpositions, each replacement has length at most \(6n-1\), and the suffix length is quadratic. Equations (1)–(4) yield a polynomial-time metric reduction from the zero-one permanent to the prescribed greedy coefficient. Together with membership in #P and [Ben-Dor and Halevi, Theorem 1](https://shaih.github.io/pubs/01perm.pdf#page=5), which explicitly gives a single-query polynomial-time reduction to the zero-one permanent (the metric strengthening of [Valiant's counting Turing theorem](https://doi.org/10.1016/0304-3975(79)90044-6); see also [Zankó](https://doi.org/10.1142/S0129054191000066)), this proves the asserted completeness. The reduction counts the forced greedy multiplicities of the output Dyck path throughout; it does not take a coloring profile as a separate argument.

## 4. Source scope and reproducible checks

Matherne–Morales–Selover Remark 7.13 first asks about an arbitrary monomial coefficient and then the prescribed greedy coefficient. The proof above addresses the second, more restrictive input. Computing the greedy profile first also gives hardness for the first input. Their Remark 7.14 supplies a formula in the abelian subfamily. The later [Siegl, Theorem 1.8](https://arxiv.org/abs/2509.02841) and [Sagan–Tom, Proposition 2.12](https://doi.org/10.5802/alco.468) describe special terms or supports. These descriptions do not yield this reduction or a polynomial arithmetic budget. The complexity statement is for unrestricted Dyck semilength and width.

The standard-library script CORESEARCH_27031_HARDNESS_VERIFY.py checks the queue construction against literal graph colorings for 1,227 words, the local and global marker transfers for 157 words, single-query balanced decoding in 120 instances, and the three-stage permanent gadget on 90 zero-one matrices. These finite checks supplement §§1–3, which do not depend on them. The separate CORESEARCH_27031_VERIFY.py gives an exact counter-based bounded-independence-number check against literal stable-set partitions on 625 graphs and 8,271 coefficient panels. Both complete machine-2 outputs are in CORESEARCH_27031_REPLAY.
