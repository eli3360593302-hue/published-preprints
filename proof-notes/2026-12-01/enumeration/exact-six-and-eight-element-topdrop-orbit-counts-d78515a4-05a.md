# Exact six- and eight-element topdrop orbit counts

[Research question card](../../../problems/enumeration/exact-six-and-eight-element-topdrop-orbit-counts-d78515a4-05a.md)

## Original problem

Automate the all-deck-length count of longer topdrop orbits, including the exact values at periods six and eight for which Theorem 4.3 supplies lower bounds.

Finite permutations of [n] with Krause Definition 2.1 topdrop, and exact minimum period r. The original method has a partial classification at six and eight and a sum over known valid necklaces.

[Nathan R. Krause, The Dynamics and Orbit Structure of the Topdrop Map, arXiv:2510.16679v1 §6 first paragraph (physical p20), Theorem 4.3(5),(6) and Remark 4.5 (physical pp7–8).](https://arxiv.org/pdf/2510.16679v1#page=20)

## Result

Exact six- and eight-element topdrop orbit counts.

The result uses Krause's proposed interval branching and the prescribed-position product of his §5. The construction completes that branching by keeping the original endpoint and sign data, assigning the heads exactly, and evaluating the resulting integer-length systems. It neither assumes a completed necklace classification nor enumerates all permutations to obtain the all-length formulas. Results for the two target periods and the fixed-period algorithm are one combined response to the §6 enumeration direction.

## Proof and verification

**Original scope.** Nathan R. Krause, [The Dynamics and Orbit Structure of the Topdrop Map, arXiv:2510.16679v1, §6](https://arxiv.org/pdf/2510.16679v1#page=20), proposes automating the necklace casework for longer periods. Theorem 4.3(5)–(6) and Remark 4.5 [on physical p. 8](https://arxiv.org/pdf/2510.16679v1#page=8) give lower bounds and finite data for six and eight. Here the signed-interval construction yields an exact finite algorithm for every fixed period, and evaluation gives the following six rational functions. The arXiv version cited is the one checked for the theorem, examples and bounds.

Let $O_r(n)$ be the number of orbits of size exactly $r$ for Krause's topdrop on $S_n$. For $r=6,8$ and every $n\ge 1$,
\[
 O_r(n)=\sum_{d\le n} (n-d)!\,[z^n]R_{r,d}(z).
 \tag{1}
\]
The second index is the number of distinct top values seen in an orbit. The nonzero terms are
\[
\begin{array}{c|c|l}
r&d&R_{r,d}(z)\\ \hline
6&3&\dfrac{2z^4}{(1-z)(1-z^2)}\\[3pt]
6&4&\dfrac{4z^5}{(1-z)^2(1-z^2)}\\[3pt]
6&6&\dfrac{2z^{13}}{(1-z)(1-z^2)(1-z^3)}\\[3pt]
8&4&\dfrac{6z^7}{(1-z)(1-z^2)(1-z^3)}\\[3pt]
8&5&\dfrac{2z^5(1+2z+3z^2)(1+z+4z^2)}
                   {(1-z)(1-z^2)^2(1-z^3)}\\[3pt]
8&8&\dfrac{4z^{11}(1+4z^2+6z^4+5z^6-3z^7+5z^8)}
                   {(1-z)(1-z^2)(1-z^4)(1-z^6)}.
\end{array}
\tag{2}
\]
In particular, $O_6(14)=914{,}538{,}240$ and $O_8(14)=548{,}691{,}840$, agreeing with the original finite data.

## 1. Canonical signed interval traces

Topdrop reads the first value $a$, cuts after the first $a$ positions and places that prefix at the end in reversed order. We first prescribe the successive integers $a_0,\ldots,a_{r-1}$ and track only the **original positions**, called labels in the following representation. Start from the increasing interval of original positions $[1,n]$. At every step maintain a list of disjoint nonempty intervals of original positions, each with its orientation. The intervals partition $[1,n]$. A cut can occur after a full listed interval, or in its interior. In the latter case, split it into two nonempty consecutive intervals of original positions and keep the order dictated by its current orientation. Remove the prefix of whole intervals thus delimited, reverse its order, reverse each orientation, and append it to the list. Never merge pieces. The orientations of singletons are retained as formal signs throughout.

A symbolic trace records which interval is cut at each step and whether the cut is interior or after that interval. The pieces can be labeled by their current order in the *original* position interval, renumbering when there is a split. If a positive piece with label $j$ is split, replace its signed entry by $(j,j+1)$ after increasing all larger absolute labels. Replace a negative piece by $(-(j+1),-j)$. This precisely specifies every step without knowing the lengths. At time $t$ there are at most $t+1$ intervals, so the trace search for period $r$ has at most $2^r r!$ leaves, independent of $n$.

Write the final original-order pieces as $1,\ldots,k$ with positive integer lengths $\ell_1,\ldots,\ell_k$. All prefix lengths used previously are now sums over subsets $P_t$ of these final pieces. When an earlier whole interval later splits, both children inherit its membership in each earlier prefix. Similarly record the original endpoint $H_t$ that is first just before the move. Its location is the left or right endpoint of a final piece, by passing such an endpoint to the appropriate child at any later split. This includes the step of its recording. Every choice of positive lengths realizes the prescribed cuts if one uses $a_t=\sum_{j\in P_t}\ell_j$, because both children of any interior cut then have positive length. The initial orientation, cut structure, and labels of the pieces are uniquely recovered from the prescribed top-value word and $n$. In fact, one can run the actual cuts on a numbered reference deck while assigning the given values to the cut lengths. This establishes a bijection between prescribed words and trace-length choices.

The final position order is the identity precisely when the unsigned piece list in the final trace is $1,\ldots,k$ and all negatively oriented final pieces are singletons. For necessity, two disjoint original intervals have a fixed relative order in an increasing list, and a negative interval of length at least two lists two distinct original positions in decreasing order. For sufficiency, every piece is then increasing in the actual discrete deck, and the pieces occur in original order.

## 2. Realizing the head values and removing shorter periods

Let $F_{r,d}(z)$ enumerate the chronological top-value words satisfying the terminal position identity and using $d$ distinct top values, by total length $n$, with start distinguished. A word of this kind is realized by a permutation if and only if its specified head positions and values have the same equality pattern:
\[
 H_s=H_t\quad\Longleftrightarrow\quad
 \sum_{j\in P_s}\ell_j=\sum_{j\in P_t}\ell_j
 \qquad(0\le s<t<r).
 \tag{3}
\]
Here $H_s=H_t$ means equality as original discrete positions. The necessity is immediate from distinct cards. If it holds, the constraints assign a partial bijection from original positions to values. Complete it by an arbitrary bijection of unused positions and unused values. Induction through the trace certifies every prescribed head. There are exactly $(n-d)!$ completions, in agreement with the factorial factor in Krause's Theorems 4.1–4.2. This is the same head assignment criterion used in the separately frozen period-seven feasibility proof, now evaluated by counting solutions in the signed-interval templates.

Heads in distinct final intervals are at distinct positions. In an interval where both endpoints are ever visited, their equality means exactly $\ell_j=1$. Such intervals can be split into singleton and length-at-least-two cases, with the singleton forced whenever the final piece has negative sign. In all other intervals, the equality pattern is already fixed. After the split, (3) is a list of linear equalities and disequalities in the lengths. The condition on the final shape and the classes of original head positions determine $d$. This gives a finite length-counting algorithm for $F_{r,d}$. Before imposing the equalities, at most $\binom{n-1}{k-1}$ length choices could occur in any one trace. For fixed $r$, even direct coefficient computation therefore needs $O_r(n^r)$ arithmetic operations. It can be smaller after the forced singletons and linear constraints are considered.

A permutation counted by the $r$-return has a minimal period $j\mid r$. Its chronological word in the $r$ steps repeats the word from $j$ steps, so the number $d$ is conserved in this comparison. Hence
\[
 R_{r,d}(z)=\frac{1}{r}\sum_{j\mid r}\mu(r/j)F_{j,d}(z).
 \tag{4}
\]
Indeed, multiplication by $(n-d)!$ gives the number of initial permutations from the corresponding return, and Möbius inversion leaves the starts of exact period $r$. Each such orbit has exactly $r$ starts. Using chronological words throughout covers *all* actual orbit multiplicities, also when the head word itself repeats with a shorter period. For the single deck in $S_1$, $F_{r,1}$ has coefficient $1$, which gives no contribution to (4) for $r>1$.

## 3. Exact rational evaluation of the length systems

For completeness, the following procedure computes the rational functions of (4) using only integer and rational arithmetic. First subtract the required minima from all interval lengths, keeping fixed singletons out of the free coordinates. Write the remaining lengths as $y_i\ge0$ and recover $n=L+\sum_i y_i$, where $L$ is the sum of the minima. Use inclusion–exclusion for the disequalities in (3) by subtracting the systems with their linear form equal to zero. Canonical row reduction collects identical systems. Thus each term counts nonnegative integer solutions of a set of affine equalities $A y=b$, weighted by $z^{L+\sum_i y_i}$, and tagged by the fixed $d$.

Introduce one extra nonnegative integer coordinate $t$, giving the pointed rational cone $A y=b t$, $y,t\ge0$. Recover the affine equality count by taking the coefficient of $u^1$ in the weight $u^t z^{\sum_i y_i}$. Extreme rays are found by scanning coordinate supports: on the support of an extreme ray the restricted linear system has a one-dimensional nullspace with a strictly positive spanning vector. Conversely, such a support specifies an extreme ray. To see the first claim, if the nullspace is larger, a small perturbation in a direction independent of a given positive interior point of the support gives two nonproportional feasible points with that point as their midpoint. For the converse, summands on a nonnegative coordinate face cannot gain any coordinates outside that support. Each ray is scaled to a primitive integer vector.

Triangulate the cone by pulling a ray through the triangulated facets that do not contain it. This is the usual vertex-coning construction on the compact cross-section $\sum_i y_i+t=1$. The facets of any coordinate face come from the maximal proper restrictions among the zero-coordinate faces, and the dimension test identifies the facets. Choose a generic vector $\eta$ in the relative interior of the cone. The implementation searches positive combinations of all rays with weights $(1,B,B^2,\ldots)$. In each full-dimensional simplex all coordinates of $\eta$ in its ray basis must be nonzero. Each forbidden coordinate is a nonzero polynomial in $B$ because the corresponding linear functional does not vanish on the whole ray span. There are finitely many such polynomials. For each cone of the triangulation, declare a facet open when its corresponding coordinate of $\eta$ is negative and closed when it is positive. This partitions the original closed cone: an arbitrary point is assigned to the unique simplex containing its sufficiently small displacement in the $\eta$ direction in its relative interior.

For any simplicial cone, replace ray coordinates by integer parts and a half-open fundamental parallelepiped. Its ray coefficient intervals are $[0,1)$ for closed facets and $(0,1]$ for open facets. This gives a unique decomposition of every lattice point of that half-open cone as a lattice point of the parallelepiped plus a nonnegative integral combination of primitive rays. A parallelepiped lattice point $p$ therefore contributes
\[
 \frac{u^{p_t}z^{\sum_i p_{y_i}}}
      {\prod_{v}(1-u^{v_t}z^{\sum_i v_{y_i}})},
\]
over the rays $v$ of that cone. All exponents of $u$ are nonnegative. For $[u^1]$, one needs only points $p$ with $p_t=0$ or $1$, and only rays of $t$-grade zero and one contribute to the extraction. Rays of zero $t$-grade have positive $z$-grade, so the result is an ordinary rational power series in $z$. This proves the rational return for each fixed $r,d$ without an assumption about any finite prefix of its coefficients.

## 4. Replay and comparison with Krause's bounds

Run *krause_topdrop_signed_interval_count_check.py* for the direct integer trace count. It produces 68 distinct syntactic systems after the local consistency tests at $r=6$, and 246 at $r=8$. Some are empty after the linear constraints. It compares every period through 8 and each size through 7 with literal deck dynamics, and matches both of Krause's $n=14$ values.

Run *krause_topdrop_rational_coefficients.py* next. It derives the rational terms from the lattice cones and implements (4) by $F_6-F_3-F_2+F_1$ and $F_8-F_4$ in the head-count index. It verifies (2) for all coefficients by clearing positive-degree denominators and comparing the resulting polynomials exactly, including checking zero terms at every other head count. It independently compares the rational coefficient specialization with direct length composition at all $n\le35$ for both periods. Both scripts use the Python standard library.

The six-period lower bound in Theorem 4.3(5) equals the $d=3,4$ contributions. The extra $d=6$ contribution begins at $n=13$. For the eight-period bound, the $d=4,5$ contributions agree with the printed combined lower bound except at $n\equiv1\pmod6$. There they exceed it by $(n-5)(n-5)!$. This difference comes from consolidating Lemmas 4.13–4.14 in that residue: their displayed expressions with their respective factorial factors give linear coefficient $139/2$ and constant $-191/2$ after factoring out $(n-5)!$, whereas Theorem 4.3(6) displays $137/2$ and $-181/2$. The bound remains valid. The extra $d=8$ term begins at $n=11$.

The result uses Krause's proposed interval branching and the prescribed-position product of his §5. The construction completes that branching by keeping the original endpoint and sign data, assigning the heads exactly, and evaluating the resulting integer-length systems. It neither assumes a completed necklace classification nor enumerates all permutations to obtain the all-length formulas. Results for the two target periods and the fixed-period algorithm are one combined response to the §6 enumeration direction.
