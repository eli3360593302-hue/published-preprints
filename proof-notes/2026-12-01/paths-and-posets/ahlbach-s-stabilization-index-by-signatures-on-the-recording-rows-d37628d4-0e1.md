# Ahlbach's stabilization index by signatures on the recording rows

[Research question card](../../../problems/paths-and-posets/ahlbach-s-stabilization-index-by-signatures-on-the-recording-rows-d37628d4-0e1.md)

## Original problem

For every finite permutation w, characterize stab(w) directly from its standard RSK recording tableau Q(w) (or from w in the ADOW wording), with no construction of the repeated skew tableau rectification and no invocation of Greene’s theorem for the characterization.

Use the Ahlbach diagonal skew tableau with one cell per row in the specified bottom-to-top reading order, repeated with disjoint increasing alphabets. Stabilization is the least positive copy count at which the last-copy entries retain their original rows.

[Ahlbach arXiv:1907.00105v2, Problem 9.5 p.55, Def. 3.2 and Lemma 8.3. Stronger wording Ahlbach–David–Oh–Wu arXiv:2009.02644v2, Problem 4.0.4 p.23.](https://arxiv.org/pdf/1907.00105v2#page=55)

## Result

Ahlbach [Tableau Stabilization and Rectangular Tableaux Fixed by Promotion Powers](https://arxiv.org/pdf/1907.00105v2#page=55), Open Problem 9.5, and the explicit stronger formulation in Ahlbach–David–Oh–Wu [Tableau Stabilization and Lattice Paths](https://arxiv.org/pdf/2009.02644v2#page=23), Open Problem 4.0.4. The result provides an exact statistic for every standard recording tableau, with independent word operations. It neither builds the inflated skew tableau rectification nor invokes Greene's theorem. The reading order here is bottom row to top, and within each row left to right.

## Proof and verification

Scope: Ahlbach [Tableau Stabilization and Rectangular Tableaux Fixed by Promotion Powers](https://arxiv.org/pdf/1907.00105v2#page=55), Open Problem 9.5, and the explicit stronger formulation in Ahlbach–David–Oh–Wu [Tableau Stabilization and Lattice Paths](https://arxiv.org/pdf/2009.02644v2#page=23), Open Problem 4.0.4. The result provides an exact statistic for every standard recording tableau, with independent word operations. It neither builds the inflated skew tableau rectification nor invokes Greene's theorem. The reading order here is bottom row to top, and within each row left to right.

## 1. The statistic

Let \(w\in S_n\), \(n\ge1\), with standard recording tableau \(Q=Q(w)\). Let \(b_j\) be the row of the entry \(j\) of \(Q\), with top row numbered 1. Put \(h=\max b_j\) and \(a_j=h+1-b_j\). For \(q\ge1\), form the word \(U_q\) by concatenating, in order \(j=1,\ldots,n\), the blocks
\[
  (a_j,\ a_j+h,\ \ldots,\ a_j+(q-1)h).
\]
Use the ordered alphabet \([qh]\).

For each \(i\in[qh-1]\) the following sweep acts on a word written in the same order as \(U_q\).

1. Scan right to left with a counter initially zero. Ignore letters other than \(i,i+1\).
2. At an \(i\), increase the counter by one. At an \(i+1\) with positive counter, decrease the counter by one and leave the letter unchanged.
3. At an \(i+1\) with zero counter, change it to \(i\). Leave the counter zero.

Apply the sweeps in the sequence
\[
  (1),\ (2,1),\ (3,2,1),\ \ldots,\ (qh-1,\ldots,2,1).
\]
In the resulting word count each letter \(1,\ldots,n\), padding with zeros for letters outside the alphabet. Call this vector \(H_Q(q)\), and use \(H_Q(0)=\boldsymbol 0\). Then
\[
  \boxed{\displaystyle
  \operatorname{stab}(w)
   =\min\big\{q\ge1: H_Q(q)-H_Q(q-1)=(1,\ldots,1)\big\}.}
\]
If the input is \(w\) itself, the same formula works with \(h=n\) and \(a_j=w_j\) in place of the recording row data. The statistic reads only integer words and their content. In particular neither the recording-only route nor the permutation route runs any insertion or slide.

As a small example take recording rows \((1,1,2)\), hence \(a=(2,2,1)\). One copy yields \((2,1,0)\), two copies \((3,2,1)\), so the answer is 2. The letter compression here uses just the two recording rows; the canonical permutation in the proof is \(231\).

## 2. What the sweeps compute

For a word \(u\) on \([m]\), work with the path of letter counts of its reversal. A root sweep is the type-\(A\) Pitman transform on these prefix counts \(x(t)\):
\[
  x(t)\ \longmapsto\
  x(t)-\min_{0\le s\le t}\big(x_i(s)-x_{i+1}(s)\big)
                 (\mathbf e_i-\mathbf e_{i+1}).
\]
Indeed, the minimum decreases exactly at the \(i+1\)'s with zero counter, and the formula changes just these increments from \(\mathbf e_{i+1}\) to \(\mathbf e_i\). All other increments are unchanged. The listed sequence is a reduced word of the reversal permutation in \(S_m\): the next descending block moves the new rightmost element to the front of the already reversed block. The sum coordinate is fixed. By Biane–Bougerol–O'Connell [Corollary 2.9](https://arxiv.org/pdf/math/0403171v2#page=9) the path after all sweeps has every prefix count weakly decreasing in the letter indices. Reversing the scanning order would give a different rule for row insertion; the two words \(12,21\) already distinguish the conventions.

The endpoint of this path is the ordinary row-insertion shape of \(u\). Here is the argument using only the coplactic operations. In the original order of \(u\), pair an \(i+1\) with a later \(i\) by the ordinary parenthesis matching. The unpaired \(i+1\)'s are just the letters the reverse scan changes. A sweep is the maximal power of the elementary raising operation on this pair of letters (van Leeuwen, [§3.1 and Proposition 3.2.3(1)](https://ir.cwi.nl/pub/4773/04773D.pdf#page=15)). Replace \(u\) in the proof by the row word of its ordinary insertion tableau, which is Knuth-equivalent to \(u\). Elementary raising respects Knuth equivalence and is available on both representatives at the same stages. On a straight semistandard tableau read bottom-up by rows, an elementary raise changes an entry and preserves both semistandardness and the diagram (van Leeuwen, §3.2). Therefore the final word is Knuth-equivalent, and in particular has the same multiset of letters, as the word of a straight semistandard tableau on the original diagram with no raise possible.

In such a tableau all entries in row \(i\) equal \(i\). In the reverse row word its first entry is the rightmost of the first row, hence must be 1 by the decreasing prefix counts. With rows \(1,\ldots,i-1\) filled by their row numbers, every entry in row \(i\) is at least \(i\) by strict columns. If the rightmost entry in row \(i\) exceeded \(i\), at its reading time it would violate a prefix inequality with its predecessor letter, which has count zero. Thus the endpoint of the scans has as its letter multiplicities exactly the original diagram's row sizes, ordered from the top. This proof of conversion to shape uses neither a disjoint-subsequence maximum nor Greene's theorem. The straight tableau is used in the correctness argument, and never as a state of the computation.

## 3. Why the compressed word has the right shape

Let \(y\in S_n\) be the bottom-to-top row word of \(Q\) and let \(v=y^{-1}\). Ordinary insertion of \(y\) gives \(P(y)=Q\), so inverse symmetry gives \(Q(v)=Q\). Consequently \(v\) and \(w\) have the same stabilization index by Ahlbach Lemma 8.3. In fact their rectification shapes at each \(q\) agree by the argument of Ahlbach Theorem 3.6, though the index equality suffices.

For two entries \(j<k\) of \(Q\), the positions \(v_j,v_k\) in its word satisfy
\[
  v_j<v_k \quad\Longleftrightarrow\quad b_j\ge b_k.
\]
The strict row case is the bottom-up reading order. In a common row the earlier numerical entry is to the left. In the original inflated skew tableau of \(v\), its reading word is the concatenation over \(j=1,\ldots,n\) of
\[
  (v_j,\ v_j+n,\ \ldots,\ v_j+(q-1)n).
\]
Order of values in distinct copies is determined entirely by the copy index. The same is true in \(U_q\) with scale \(h\). Among letters in one copy, the row number sorts in the reverse order, and repeated letters of \(U_q\) (same recorded row and same copy) are ranked in their word order under stable standardization, precisely according to \(v_j<v_k\). Thus the displayed inflated permutation is exactly the stable standardization of \(U_q\). Stable standardization preserves ordinary row-insertion shape. This is the usual stable-tie rule for row insertion (equal letters retain their input order, corresponding to bumping the first strictly larger entry). By the word-shape calculation and Ahlbach Lemma 2.10, \(H_Q(q)\) is the shape of the required rectification, padded by zeros; for the permutation-input variant this follows at once without standardizing.

For clarity, no row can have been dropped by truncating the signature vector to \(n\) entries. Initially the diagonal skew shape has \(n\) rows, and a legal inward jeu-de-taquin slide moves an entry only up or left, so no rectification cell goes beyond row \(n\). This establishes the truncation by the original geometric definition, without Schensted's decreasing-subsequence theorem either.

## 4. Return to the original first copy count and time bound

The last-copy entries are the largest \(n\) entries. The straight shapes from \(q-1\) and \(q\) are nested by restriction to the earlier alphabet (Ahlbach Remark 3.3). Hence their coordinate difference counts the last-copy entries in each row. Since that copy starts with one cell in each of rows \(1,\ldots,n\), with moves only up or left, this vector is all ones exactly when every last-copy entry ends in its own row. One can also apply Ahlbach Definition 3.2(c) verbatim. This verifies the displayed minimum for all original inputs.

For a finite search without assuming a bound proved by Greene, use Ahlbach Lemma 3.9, which proves eventual stabilization and persistence by bounding upward slides. In the original diagonal \(\mu=(n-1,n-2,\ldots,0)\), that proof bounds the first stable copy count by \(1+\sum_{j=0}^{n-1}j^2\). One can simply double the tested \(q\) until the condition succeeds and binary-search down to its first occurrence. One \(H_Q(q)\) requires \(O(nh^2q^3)\) elementary operations and \(O(nq+qh)\) storage for \(qh(qh-1)/2\) sweeps through \(nq\) letters. With true answer \(s\), the search uses \(O(1+\log s)\) pair tests with every \(q\le2s\). This is polynomial with the Greene-free cap just given. The algorithm can also use the older stronger \(n\)-cap for speed. It never needs to prove, look up or evaluate a Greene invariant.

## 5. Reproduction and provenance

CORESEARCH_27277_SIGNATURE.py implements the direct statistic on recording row sequences. Running it with \(\texttt{--verify 8}\) checks 5,461 arbitrary short four-letter words against ordinary row insertion for the sweep orientation. Separately it checks all 1,115 recording classes and 8,379 canonical copy stages, and compares the original indexed last-copy condition by literal row insertion for each of the 46,233 permutations of sizes 1 through 8. The finite verification runs insertion exclusively on the independent test side. It is unnecessary for the all-size proof.

The generic shape engine belongs to the existing Pitman/coplactic machinery just cited. See also O'Connell [Theorem 3.1](https://arxiv.org/pdf/math/0203177v3), which gives a related shape calculation in its column-insertion and reversed-word convention. The present use requires the stable standardization of the compressed recording-row copy blocks and the consecutive-copy endpoint comparison. The first of these uses the same recording-row position order as #27266 v4623, replacing its chain-union network by the ordered word sweeps above. The last check is Ahlbach's own original stabilization criterion. The source, thesis, author bibliography, ADOW, related tableau-stabilization and crystal literature, and public GitHub/Lean exact-statement routes were checked. These supply the named ingredients. No prior exact stabilized index criterion by these signatures was located.
