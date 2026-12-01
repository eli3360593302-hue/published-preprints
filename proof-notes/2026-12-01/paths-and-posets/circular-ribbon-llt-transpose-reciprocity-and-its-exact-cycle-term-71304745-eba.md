# circular ribbon LLT transpose reciprocity and its exact cycle term

[Research question card](../../../problems/paths-and-posets/circular-ribbon-llt-transpose-reciprocity-and-its-exact-cycle-term-71304745-eba.md)

## Original problem

Does transpose omega reciprocity (Lemma 21, swapping strict and weak corners and q to 1/q) generalize to every circular decorated ribbon LLT diagram?

Every legal cyclic area sequence and simultaneous strict and weak outer corner marks from Definition 18. Marked strict edges impose x(u)<x(v), weak impose x(u)>=x(v), ordinary arcs alone carry ascents.

[Question 23 after Lemma 21, p.15; Definitions 18 and Proposition 19 give colored circular arc conventions and symmetry.](https://arxiv.org/pdf/1705.10353v2#page=15)

## Result

For $B\subseteq A$, $T\subseteq W$, let $D_{B,T}$ have all vertices and arc set $S\cup B\cup T$. The exact formula is

$$
q^{|A|}G_{\nu^\star}(\mathbf x;q^{-1})-\omega G_\nu(\mathbf x;q)
 =
 \sum_{\substack{B\subseteq A,\ T\subseteq W\\D_{B,T}\ \mathrm{cyclic}}}
 (q-1)^{|B|}(-1)^{|T|}L_{D_{B,T}}(\mathbf x). \tag{1}
$$

The difference is a polynomial, and the right-hand side is symmetric as a whole. With $W=\varnothing$, the uncorrected transpose law holds identically if and only if $A\cup S$ is acyclic. For general markings, if $A\cup S\cup W$ is acyclic the correction vanishes. This includes the ordinary diagram family of Lemma 21, where every arc and corner respects the same linear order.

## Proof and verification

Original: Alexandersson–Panova, *LLT polynomials, chromatic quasisymmetric functions and graphs with cycles*, Discrete Math. 341 (2018), 3453–3482, [arXiv:1705.10353v2, p.15](https://arxiv.org/pdf/1705.10353v2#page=15), Question 23 after Lemma 21. They ask whether the marked-diagram transpose reciprocity extends to the circular arc setting. The answer is an exact circular formula with a cycle term. The unchanged formula already fails on a pure directed cycle. The proof applies simultaneously to all strict and weak markings in their Definition 18.

## Statement

Let \(\nu=(a,S,W)\) have vertex set \([n]\), usual (ordinary) directed arc set \(A\), strict corner set \(S\), and weak corner set \(W\). For \(i\to j\) strict the condition is \(f(i)<f(j)\), and for \(i\to j\) weak it is \(f(i)\ge f(j)\). Only the usual arcs in \(A\) count towards the ascent number. Let \(r(i)=n+1-i\) and let \(a^{\mathsf T}\) have arcs \(r(j)\to r(i)\) for \(i\to j\in A\). Transpose the marked corners in the same way, and set \(\nu^\star=(a^{\mathsf T},W^{\mathsf T},S^{\mathsf T})\).

For a directed graph \(D\), write \(L_D(\mathbf x)\) for the weak coloring enumerator
\[
 L_D(\mathbf x)=\sum_{\substack{f:[n]\to\mathbb N\\
                  f(i)\le f(j)\text{ for }i\to j\in D}}\prod_i x_{f(i)} .
\]
This enumerator is always quasisymmetric. Equivalently, collapse each strongly connected component to a vertex of weight equal to its size, then use weak increasing colors on the condensation DAG and weight \(x_c^s\) for a component of size \(s\) colored \(c\).

For \(B\subseteq A\), \(T\subseteq W\), let \(D_{B,T}\) have all vertices and arc set \(S\cup B\cup T\). The exact formula is
\[
 q^{|A|}G_{\nu^\star}(\mathbf x;q^{-1})-\omega G_\nu(\mathbf x;q)
 =
 \sum_{\substack{B\subseteq A,\ T\subseteq W\\D_{B,T}\ \mathrm{cyclic}}}
 (q-1)^{|B|}(-1)^{|T|}L_{D_{B,T}}(\mathbf x). \tag{1}
\]
The difference is a polynomial, and the right-hand side is symmetric as a whole. With \(W=\varnothing\), the uncorrected transpose law holds identically if and only if \(A\cup S\) is acyclic. For general markings, if \(A\cup S\cup W\) is acyclic the correction vanishes. This includes the ordinary diagram family of Lemma 21, where every arc and corner respects the same linear order.

## Proof

**Legal transpose.** Lift the circle to integers and use lengths \(1,\ldots,n-1\) for ordinary arc cells. The local inequalities \(a_{i+1}\ge a_i-1\) are equivalent to closure of the cells under taking subintervals: if a lift \(i\to j\) is present, then each \(i\le u<v\le j\) is present. One direction follows from \(a_u\ge a_i-(u-i)\), and the converse follows from row closure and the single subinterval obtained by moving the left endpoint one step right. Reflecting endpoints and reversing their order preserves lengths, subinterval inclusion, and the simultaneous translation by \(n\). It therefore gives a legal circular area sequence. The outer corner criterion is an absent cell whose two immediate subintervals are present, with the main diagonal serving as the boundary for length-one cells. Reflection interchanges the two subintervals and preserves the criterion. This is precisely the transpose of Lemma 21 on the ordinary lift.

**Original side.** For every coloring write \(I_{ij}=\mathbf 1_{f(i)<f(j)}\), \(J_{ij}=\mathbf 1_{f(i)\le f(j)}\). An ordinary arc contributes \(1+(q-1)I_{ij}\). A forced strict corner contributes \(I_{ij}\); a weak corner with the convention of Definition 18 contributes \(1-I_{ij}\). Expanding the products gives
\[
 G_\nu(\mathbf x;q)=
 \sum_{B\subseteq A,\ T\subseteq W}(q-1)^{|B|}(-1)^{|T|}
 \sum_f \mathbf x^f\prod_{ij\in S\cup B\cup T} I_{ij}. \tag{2}
\]
A cyclic \(D_{B,T}\) has no strict coloring, and otherwise the internal sum is \(K^<_{P}\) for the reachability poset \(P\). Use the fundamental-basis complement \(\Omega F_D=F_{[n-1]\setminus D}\) in degree \(n\). This map restricts to \(\omega\) on symmetric functions by the fundamental expansion of Schur functions and transposition of standard tableaux. For a poset, \(\Omega\) exchanges its strict and weak partition enumerators. For verification, a linear extension of the poset has descent mask in an order-compatible labeling in the weak case; for the strict case, reverse all labels to complement that mask. Sorting by color and then increasing label proves the formula for both kinds of colorings. In the strict case comparable endpoints have decreasing labels and force an intervening descent. In the weak case ties of comparable elements respect their compatible labels. AP Proposition 19 gives symmetry of (2). Apply \(\Omega\) termwise and retain only acyclic terms, with internal sum now \(L_{D_{B,T}}\).

**Transposed side.** Pull its colors back through \(r\). For every usual arc \(i\to j\) the ascent indicator in the transpose is \(\mathbf 1_{f(j)<f(i)}=1-J_{ij}\). Absorb the factor \(q^{|A|}\) one ordinary arc at a time. Its contribution \(q^{1-(1-J_{ij})}=1+(q-1)J_{ij}\). A former strict corner is a weak corner on the reversed arc, so its new condition is \(f(j)\ge f(i)\) and contribution \(J_{ij}\). A former weak corner is a strict corner on the reversed arc and contributes \(1-J_{ij}\). Expand this product. It is exactly the sum over all \(B,T\) with weight \((q-1)^{|B|}(-1)^{|T|}\) and internal weak enumerator \(L_{D_{B,T}}\). Subtract the acyclic terms obtained from (2), proving (1). Within a strongly connected component of a weakly constrained digraph, mutual reachability forces equality of colors. Assigning a single color to each component under the weak condensation constraints gives all weak colorings, proving the weighted description in the statement.

If \(W=\varnothing\) and \(A\cup S\) has a directed cycle, the term \(B=A\) occurs in (1), and specializing to \(q>1\) and the one-letter alphabet \(x_1=1\) makes this term positive and all other terms nonnegative. Thus the correction cannot vanish identically. The reverse direction and the general sufficient acyclic condition follow from the empty indexing set in (1).

## Counterexamples to an unchanged law

For \(a=(1,\ldots,1)\), \(n\ge3\), with no marks, the graph is the directed \(n\)-cycle and is fixed by transpose. Its only cyclic subset is \(A\), and its weak enumerator is \(p_n\). Thus
\[
 \omega G_{(1,\ldots,1)}(\mathbf x;q)
   =q^nG_{(1,\ldots,1)}(\mathbf x;q^{-1})-(q-1)^n p_n.
\]
There is also a strictly decorated counterexample if markings are required: on the same \(n\)-cycle, \(n\ge3\), mark a single length-two outer corner \(i\to i+2\) strict. It is absent among usual arcs and both adjacent length-one cells are present, so the marking is legal. Its union with the usual arcs is cyclic, and the strict-only criterion shows that its correction is nonzero.

## Exact check and prior boundary

The included CORESEARCH_27096_VERIFY.py checks all cyclic area sequences without rotation quotient through n=4 and every strict/weak/unmarked assignment on their outer corners, then six n=5 area sequences with every assignment. The per-size counts through n=4 are 1, 16, 154, 1378. Total 1,957 decorated diagrams and 18,201 full ordered-monomial polynomials. The check builds ordinary and transpose coefficients directly from literal words, obtains the left transformation using Boolean monomial-to-fundamental inversion, and independently enumerates the weak colorings of cyclic selected masks. The proof has all original quantifiers and does not need the finite check.

AP Lemma 21 is the ordinary reciprocity theorem. Alexandersson arXiv:1903.03998v3 Proposition 11 cites the ordinary identity; Problem 14 in that paper concerns its conjectural ordinary elementary formula. Alexandersson–Dai arXiv:2610.26294v1 Theorem B gives a different shifted e-expansion. The exact original Q23, publication lists, these successors, GitHub/Lean and exact phrases were checked, with no same general correction located; the V4 bilingual preflight returned UNAVAILABLE. The selected-arc expansion is the source AP (16) and the earlier #27058/#27084 interface. The new step here is using the same expansion in the weak reversed model, keeping the cyclic masks, and returning their equality constraints by condensation.
