# Exact dominant-pole formula for Van Nimwegen's reverse pair

[Research question card](../../../problems/enumeration/exact-dominant-pole-formula-for-van-nimwegen-s-reverse-pair-2e7d5e31-807.md)

## Original problem

Determine the exact leading subexponential asymptotic of Av_n(I_(k−2)⊕21, reverse(I_(k−2)⊕21)) for all k≥3, specifically exponent and constant multiplying 2^n.

Both patterns are ordinary classical, fixed k, then n→∞. k=3 and 4 previous exact enumerations must be credited.

[§3 Sub-Exponential Differences, explicitly unresolved exact asymptotics in the lead paragraph, constrained by Theorem 3.2.](https://arxiv.org/html/2610.28305v1#S3)

## Result

For every fixed integer $k\ge 3$, this gives the exact leading power of $n$ and the exact positive rational multiplier of $2^n$ for classical avoidance of $12\cdots(k-2)k(k-1)$ and its position reverse. The answer is a finite determinant formula in $k$, with an explicit state bound and no enumeration in the asymptotic length. The separate growth-rate conjecture in §4(1) concerns $21\oplus I_{k-4}\oplus21$ and has different patterns.

## Proof and verification

**Scope.** For every fixed integer \(k\ge 3\), this gives the exact leading power of \(n\) and the exact positive rational multiplier of \(2^n\) for classical avoidance of \(12\cdots(k-2)k(k-1)\) and its position reverse. The answer is a finite determinant formula in \(k\), with an explicit state bound and no enumeration in the asymptotic length. The separate growth-rate conjecture in §4(1) concerns \(21\oplus I_{k-4}\oplus21\) and has different patterns.

Nicholas Van Nimwegen states the exact asymptotic problem in [arXiv:2610.28305v1, §3](https://arxiv.org/html/2610.28305v1#S3). His Theorem 1.1 establishes exponential rate \(2\), and Theorem 3.1 establishes rationality from Vatter. Theorem 3.2 asserts a pure leading term and strict increase of its exponent with \(k\). Rationality by itself gives a sum over possible boundary poles. The positive difference in §3 below establishes the needed uniqueness at the leading order.

## 1. Formula

Use the states and entries \(M_k\) specified in §2. The start state is \(s\) and the terminal state is \(e\). With \(\xi=1-2z\) set
\[
 H_k(\xi)=I-\tfrac{1-\xi}{2}M_k,\qquad
 D_k(\xi)=\det H_k(\xi),\qquad
 P_k(\xi)=D_k(\xi)+\operatorname{adj}H_k(\xi)_{s,e}.
\]
For a nonzero polynomial \(f(\xi)\), let \(v(f)\) be the first degree with a nonzero coefficient. The exact answer is
\[
 d_k=v(D_k)-v(P_k)-1,\qquad
 c_k=\frac{[\xi^{v(P_k)}]P_k}{d_k!\,[\xi^{v(D_k)}]D_k},\qquad
 a_{n,k}\sim c_k\,2^n n^{d_k}.                                      \tag{1}
\]
In particular \(d_k\) is a nonnegative integer and \(c_k>0\). The finite matrix in (1) is prescribed entirely by bounded tuples of integers depending on \(k\). A coefficient check up to the explicit matrix size suffices to locate each valuation. The formula evaluates \(d_3=0,c_3=1/2\) and \(d_4=4,c_4=1/128\). It need not produce an elementary expression in \(k\).

## 2. Explicit rows of the matrix

Expose a permutation's values in increasing order. Replace each nonempty maximal interval of unexposed positions by a slot. Write \(h\) for the number of slots and number them \(1,\ldots,h\), from left to right. The intervening segments of exposed positions are numbered \(0,\ldots,h\), so segments \(i<j\) are exactly those to the left of slot \(j\). The two end segments can be empty.

For each \(1\le r\le k-1\), record the set of nondecreasing \(r\)-tuples of segment indices that occur as the support, in positional order, of a strictly increasing subsequence of the exposed values. Record the analogous set for strictly decreasing subsequences. Call the two collections \(I\) and \(J\). A state is \((h,I,J)\). State \(s\) has one slot and both collections empty. State \(e\) represents all zero-slot outcomes and has no outgoing transitions.

The width cap is
\[
 H=(k-2)^2+1.                                                       \tag{2}
\]
For each \(1\le h\le H\), the available support tuples form a set of size \(\sum_{r=1}^{k-1}\binom{h+r}{r}\). Thus the rows may be taken over \(e\) and every choice of the two collections at each allowed width, at most
\[
 1+\sum_{h=1}^{H}2^{\,2\sum_{r=1}^{k-1}\binom{h+r}{r}}
\]
rows. The unreachable rows may be dropped to compute the formula.

Here are the transition rules. Choose slot \(j\) and flags \(L,R\in\{0,1\}\) indicating whether a slot remains to the left and right of the new maximum in that slot, respectively.

1. Reject the move if there is an increasing \((k-1)\)-tuple \(v\) with \(v_{k-2}<j\le v_{k-1}\), or a decreasing \((k-1)\)-tuple \(v\) with \(v_1<j\le v_2\).
2. The new width is \(h'=h+L+R-1\). Reject \(h'>H\). Set \(\delta=L+R-1\), and send every old segment index \(i\) to \(i+\delta {\bf1}_{i\ge j}\). The new entry is in segment \(m=j-1+L\).
3. Record all the moved old tuples and the singleton \((m)\) in both collections. To the moved tuples of length \(r<k-1\) in the increasing collection append \(m\) if their original last index was \(<j\). Prepend \(m\) to the moved decreasing tuples of length \(r<k-1\) if their original first index was \(\ge j\). There are no other new monotone subsequences.
4. The result goes to \(e\) if \(h'=0\). At positive width one may reject a resulting state if a currently open slot already satisfies a rejection predicate from rule 1. Every future letter is larger than the current entries, so such a slot could never be filled legally. Use this optional pruning in \(M_k\).

The entry \(M_k[u,v]\) counts the choices yielding \(u\to v\). In rule 1, erasing the new maximum from a forbidden occurrence leaves an increasing \((k-1)\)-word with the missing maximum between its last two entries, or a decreasing \((k-1)\)-word with the maximum missing between its first two. This proves necessity and sufficiency of that rule. Rule 3 accounts separately for existing witnesses and witnesses using the new maximum, which must occur last on an increasing subsequence and first on a decreasing one. The left/right test uses old segment indices even when the new entry merges segments.

To prove (2), if an encodable completed permutation had \(h>H\) at any stage, choose one old entry between each pair of consecutive slots. These \(h-1>(k-2)^2\) representatives contain a monotone subsequence of length \(k-1\) by Erdős–Szekeres. For increasing representatives, choose a future entry from any separating slot between the last two representatives. It is larger than all \(k-1\) representatives and creates the first forbidden pattern. For decreasing representatives, a future entry from between the first two creates the reverse. Hence such width cannot occur.

For every nonempty avoider the successive occupied intervals give a unique walk \(s\to e\), from the first exposed value to the last, and the width cap and rejection tests keep that walk. Conversely any full walk determines the actual permutation by successively replacing the named slot with the chosen retained slots and the new integer. A forbidden occurrence would first be rejected when its greatest entry is placed. Each individual slot-and-flags choice is distinguished by the reconstruction even when it has the same numerical state transition as another. Thus
\[
 A_k(z)=\sum_{n\ge0}a_{n,k}z^n
       =1+[(I-zM_k)^{-1}]_{s,e}=\frac{P_k(1-2z)}{D_k(1-2z)}.       \tag{3}
\]
Both polynomials in the ratio take value \(1\) at \(\xi=1\).

## 3. Why (1) is the leading term

Van Nimwegen Theorem 1.1 gives radius of convergence \(1/2\). For \(n\ge1\) each nonempty avoider permits placing the next maximum at either end. Neither basis pattern has its maximum at an end. The two resulting families are disjoint and deleting the maximum recovers the parent, so \(a_{n+1,k}\ge 2a_{n,k}\). This gives \(a_{n,k}\ge 2^{n-1}\) for \(n\ge1\), hence \(z=1/2\) is a pole in (3). Its order is \(p=v(D_k)-v(P_k)\ge1\).

The coefficients of
\[
 B_k(z)=(1-2z)A_k(z)+z
\]
are nonnegative, including the coefficient of \(z\), which equals zero. If \(|\zeta|=1/2\) and \(\zeta\ne1/2\), then \(|B_k(r\zeta)|\le B_k(r/2)\) for \(0<r<1\). The right side is \(O((1-r)^{-(p-1)})\), with a bounded right side for \(p=1\). A pole of \(A_k\) at \(\zeta\) has the same order as the corresponding pole of \(B_k\). Its order is at most \(p-1\). Therefore the coefficient contribution of the leading real pole is unique at order \(2^n n^{p-1}\).

At the real pole the leading Laurent coefficient in the variable \(1-2z\) is \([\xi^{v(P_k)}]P_k/[\xi^{v(D_k)}]D_k>0\), since \(A_k(r/2)>0\) and diverges as \(r\uparrow1\). The binomial coefficient formula for \((1-2z)^{-p}\) now gives (1). For \(p\ge2\) the error after subtracting \(c_k2^n n^{d_k}\) is \(O(2^n n^{d_k-1})\). For \(p=1\) the error is exponentially smaller. These statements use only the ordinary partial fraction decomposition of a finite rational function.

The same reasoning applies without change to two different lengths \(k,\ell\ge3\) as in the source's Theorem 1.2. Use the increasing witness tuple lengths up to \(k-1\), decreasing ones up to \(\ell-1\), and cap \((k-2)(\ell-2)+1\) by the asymmetric Erdős–Szekeres bound. This is an additional application of (1) within the same source family.

## 4. Prior work and exact replay

The four slot operations are the classical [Albert–Linton–Ruškuc insertion encoding, EJC 12 (2005) R47, §§2 and 4](https://www.combinatorics.org/ojs/index.php/eljc/article/view/v12i1r47). Their general theory and [Vatter's INSENC, arXiv:0911.2683, §4 Proposition 3 and Theorem 2′](https://arxiv.org/pdf/0911.2683#page=5) already produce a finite automaton and an exact rational series without working in the asymptotic length. Vatter's procedure reduces configurations by checking indistinguishability after entry deletion. The matrix here retains directly the short monotone support tuples, giving explicit simultaneous numerical row predicates and an a priori size bound. The exact determination of the leading real term requires §3 in addition to a rational-series computation. The two smallest basis lengths have known exact series. In particular [Kremer–Shiu 2003](https://scholars.hkbu.edu.hk/en/publications/finite-transition-matrices-for-permutations-avoiding-pairs-of-len/) and [Vatter's thesis](https://sites.math.rutgers.edu/~zeilberg/Theses/VinceVatterThesis.pdf#page=82) contain length-four enumerative precedents, including the \(k=4\) series used here as an independent check. No simpler all-\(k\) elementary exponent or coefficient is claimed.

In the accompanying checker, three independent procedures agree on the common coefficient ranges. Direct literal permutation scanning tests the two forbidden subsequences. A second length-truncated transfer inserts the new minimum and uses, for each lower pattern order, the last possible start of its increasing-near-monotone witness and the first possible finish of its reverse. The slot transfer implements rules 1–4. For \(k=3,4\) it also constructs the full reachable matrix and reduces it by stable weighted-row partition. Matching the exact rational reconstruction through more than twice that matrix's dimension proves the reconstructed series by the Cayley–Hamilton denominator bound. The replay returned

| \(k\) | Sequence \(a_{0,k},\ldots,a_{8,k}\) | \(d_k,c_k\) from the matrices |
|---|---|---|
| 3 | 1, 1, 2, 4, 8, 16, 32, 64, 128 | \(0,1/2\) |
| 4 | 1, 1, 2, 6, 22, 86, 330, 1206, 4174 | \(4,1/128\) |
| 5 | 1, 1, 2, 6, 24, 118, 668, 4124, 26476 | Formula (1), with no matrix-size claim at \(k=5\) |

The \(k=3,4\) raw reachable sizes are 14 and 6589, and the respective weighted quotients have sizes 4 and 21. The literal comparison is through \(n=7\), the two transfers through \(n=8\), and a separate run of the minimum transfer at \(k=5\) reaches \(n=24\). All numerical tests are illustrative checks of the general proof rather than assumptions in (1).
