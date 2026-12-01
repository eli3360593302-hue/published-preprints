# The all-budget almost-square permutation generating functions

[Research question card](../../../problems/enumeration/the-all-budget-almost-square-permutation-generating-functions-62074512-350.md)

## Original problem

For every positive integer k write the ordinary generating function by the number n of external points with exactly k internal points as R_k(u) at u=C(t). Determine explicit general R_k(u), and decide the conjectured polynomial form R_k(u)=8(u−1)^4 u^{k−3} P_k(u)/(2−u)^{4+4k}.

Ordinary permutations, internal means none of left/right min/max records, n>=4 external points, k>=1 fixed. Exterior is unrestricted square after deleting internal points; do not restrict the exterior to Av321.

[Borga–Duchi–Slivken, Almost square permutations are typically square, Ann. IHP 57(4), 1834–1856, §2 Theorem 2.1, equation (3) and following paragraph, physical pp. 5–6 of arXiv:1910.04813v2. DOI https://doi.org/10.1214/20-AIHP1135.](https://arxiv.org/pdf/1910.04813v2#page=5)

## Result

Every integer $k\ge1$, ordinary permutations with exactly $k$ points that are none of the four left/right minima/maxima. The size variable in the target counts external points. The same transfer gives the nonempty square series at $k=0$.

## Proof and verification

**Scope.** Every integer \(k\ge1\), ordinary permutations with exactly \(k\) points that are none of the four left/right minima/maxima. The size variable in the target counts external points. The same transfer gives the nonempty square series at \(k=0\).

**Original question.** Borga–Duchi–Slivken, *Almost square permutations are typically square*, Annales de l'Institut Henri Poincaré, Probabilités et Statistiques 57(4), 1834–1856 (2021), [journal DOI](https://doi.org/10.1214/20-AIHP1135), [arXiv:1910.04813v2, §2, Eq. (3), physical pp. 5–6](https://arxiv.org/pdf/1910.04813v2#page=5). They ask for the general explicit rational functions \(R_k(u)\) and conjecture that
\[
 \sum_{n\ge4}|\operatorname{ASq}(n,k)|x^n=R_k(C(x)),
 \qquad R_k(u)=\frac{8(u-1)^4u^{k-3}}{(2-u)^{4+4k}}P_k(u).
\]
Here \(C=1+xC^2\), \(\operatorname{ASq}(n,k)\) has total length \(n+k\), and \(P_k\) is to be a polynomial. We give a three-function univariate rational recursion indexed only by \(k\), prove the displayed form, and recover \(P_k(2)=2^{4k-1}k!\) from their Theorem 1.1.

The predecessor Disanto–Duchi–Rinaldi–Schaeffer, [*Permutations with few internal points*, Electronic Notes in Discrete Mathematics 38 (2011), 291–296](https://doi.org/10.1016/j.endm.2011.09.048), and [Duchi's HDR, Ch. 4, Theorem 7 and after](https://www.irif.fr/~duchi/hdrDuchi.pdf#page=92), already give generic quadratic algebraicity and calculations for \(k\le3\). Borga et al. explain the size variable adjustment and a missing factor \(x\) in their predecessor's printed normalization. The four insertion operations, the extremal-slot restriction and the three endpoint phases at \(k=0\) are the square-permutation construction of [Albert–Linton–Ruškuc–Vatter–Waton, *On convex permutations*, §3, Theorem 3.1](https://research-repository.st-andrews.ac.uk/bitstream/handle/10023/2000/convex.pdf?sequence=1#page=7). Table (A) extends this comparison by recording the status of each new maximum with any internal budget. Formula (B) eliminates height with two small kernel roots, and §§3–5 return the conjectured pole form. Borga et al. observe that the conjectured form and special value \(P_k(2)\) would give their fixed-budget asymptotic; our proof establishes the form and then recovers the special value from their independently proved asymptotic. The separate \(321\)-avoiding exterior question in Theorem 2.2 is outside this scope.

## 1. Insertion histories and the internal weight

A slot denotes a nonempty contiguous run of as-yet uninserted values. Insert the values in increasing order, starting in one slot. The four replacements of a chosen slot are \(p,\ \square p,\ p\square,\ \square p\square\), where \(p\) is the new largest placed value. The replacements are unique for any finished permutation: restrict it to the values already placed and put one slot in each nonempty remaining run. Conversely, every insertion history that ends with zero slots yields that permutation and all slots seen in it have nonempty final realizations. There are never adjacent slots.

At its insertion, \(p\) is an internal point exactly when there is an earlier placed point on **each** side before the step and a surviving slot on **each** side after the step. In fact the earlier placed points are precisely the smaller values; each unfilled slot contains at least one larger value in any completion. Thus the mark for \(p\) anticipates the actual internal status without depending on future choices within the surviving slots.

Let \(h\) be the number of slots and distinguish phases \(A\) with both ends open, \(B\) with exactly one end open, \(C\) with both ends closed. We use these names only after the first insertion. Phase \(B\) aggregates both mirror orientations, whose multiplicities to all aggregate states are equal. Use \(q\) for an internal mark. A down, flat or up step changes \(h\) by \(-1,0,+1\). The initial insertion either terminates, starts \(B_1\) with multiplicity two, or starts \(A_2\) with multiplicity one. The remaining table is
\[
\begin{array}{c|c|c|c|l}
\text{phase} & \text{same phase up}&\text{same phase flat}&
\text{same phase down}&\text{different phase}\\\hline
A,\ h\ge2&2+q(h-2)&2+2q(h-2)&q(h-2)&B\text{ down }2,\ B\text{ flat }2\\
B,\ h\ge2&1+q(h-1)&2+q(2h-3)&1+q(h-2)&C\text{ down }1,\ C\text{ flat }1\\
B,\ h=1&1&1&0&C\text{ flat }1,\ \text{finish }1\\
C,\ h\ge2&qh&2+2q(h-1)&2+q(h-2)& \\
C,\ h=1&q&2&0&\text{finish }1 .
\end{array}
\tag{A}
\]
Here the different-phase and terminal entries are all external. To check the table, each of the \(h-2\) nonextreme slots has lower points and untouched slots on both sides. Each of its four replacements is internal and stays in the phase, with one up, two flat and one down. At an open extremity, none of the four replacements is internal. Two of them close that end (down or flat); the other flat and the split leave it open. At a closed extremity with \(h\ge2\), the split and the flat retaining a slot toward the outside are internal; fill and the other flat are external. The two extremities in \(C_1\) refer to the same slot. Its split alone is internal. The only slot in \(B_1\) is open at one end and its fill finishes rather than creating a slotless prefix in \(C\).

## 2. Rational functions from the table

Use \(x\) for **total** length for the rest of this section. In each prefix series \([q^k]\), assign a catalytic factor \(v^{h-2}\) in phase \(A\) and \(v^{h-1}\) in \(B,C\). Write the resulting formal series as \(\mathcal A_k(v),\mathcal B_k(v),\mathcal C_k(v)\). All negative indices give zero. Write \(y=xC(x)\), \(e=1-y\), \(d=2x\), \(g=1-2x\), and \(v=w/(1-w)\), so \(x=y(1-y)\). Define \(a_k,b_k,c_k\) by
\[
 (\mathcal A_k(v),\mathcal B_k(v),\mathcal C_k(v))
        =(1-w)(a_k(w),b_k(w),c_k(w)).
\]
In the following formulas \(D_0f=(f(w)-f(0))/w\), \(\mathcal D_s f=(f(w)-f(s))/(w-s)\), and primes are \(w\)-derivatives. The removable equal-argument values are defined by continuity or formal differentiation. With \(\delta_k=[k=0]\), the explicit calculation is
\[
\begin{aligned}
a_k(w)&=\frac{x\{\delta_k+(1-w)a'_{k-1}(w)-a_{k-1}(w)\}}{g-w},\\
J_k(w)&=2x\delta_k+2x a_k(w)
       +x\{(1-w)b'_{k-1}(w)-D_0 b_{k-1}(w)\},\\
b_k(w)&=\frac{\mathcal D_y(wJ_k(w))}{e-w},&
 b_k(0)&=\frac{J_k(y)}{e},\\
I_k(w)&=x\{D_0 b_k(w)+c'_{k-1}(w)-D_0 c_{k-1}(w)\},\\
c_k(w)&=\mathcal D_d(w I_k(w)),&
 c_k(0)&=I_k(d),\\
F_k(x)&=x\{\delta_k+b_k(0)+c_k(0)\}.
\end{aligned}
\tag{B}
\]
Then \(F_k\) is the series for completed nonempty permutations with exactly \(k\) internal points, counted by total length, and the desired expression is \(R_k(C(x))=x^{-k}F_k(x)\) for \(k\ge1\). In (B) one can set \(y=(u-1)/u\), and each stage is a finite list of rational operations, derivative, and removable divided-difference evaluation. Both \(b_k(0)\) and \(c_k(0)\) are provided explicitly for the next stage.

Here are the elimination details. In phase \(A\) the same-budget operator before multiplication by \(x\) is \(2(1+v)\mathcal A_k\), with initial \(x\delta_k\). The one-mark operator on \(\mathcal A_{k-1}\) is \((1+v)^2\partial_v\), since its coefficient at \(v^i\) is sent to \(i(v+2+v^{-1})v^i\). In phase \(B\) the initial plus incoming term is \(2x\delta_k+2x(1+v)\mathcal A_k\). The same-budget operator is
\[
(2+v+v^{-1})\mathcal B_k-(1+v^{-1})\mathcal B_k(0).
\]
The one-mark operator is
\[
(1+v)^2\mathcal B_{k-1}'-
  (1+v^{-1})(\mathcal B_{k-1}-\mathcal B_{k-1}(0)).
\]
Indeed it sends \(v^i\) for \(i\ge1\) to \(v^i((i+1)v+(2i-1)+(i-1)v^{-1})\), and sends \(1\) to zero, as in (A). In phase \(C\), the incoming term is
\(
x(\mathcal B_k+(\mathcal B_k-\mathcal B_k(0))/v)
\).
The same-budget operator is \(2\mathcal C_k+2(\mathcal C_k-\mathcal C_k(0))/v\). The one-mark operator is
\[
(1+v)^2\mathcal C_{k-1}'
    +v\mathcal C_{k-1}-(\mathcal C_{k-1}-\mathcal C_{k-1}(0))/v,
\]
including the marked split from \(C_1\). Multiplication by \(x\) pays for one new point in each operator.

Now \((1+v)^2\partial_v=\partial_w\), and the \(B,C\) equations respectively become
\[
 [w(1-w)-x]b_k(w)=wJ_k(w)-x b_k(0),
 \qquad
 (w-d)c_k(w)=wI_k(w)-d c_k(0).
\]
Each coefficient of the original prefix series is polynomial in \(v\), with finitely many histories, so substituting \(w=y(x)\) or \(d(x)\), each with zero constant term, is legitimate in the formal series. The first equation at \(y\) gives \(x b_k(0)=yJ_k(y)\), and \(w(1-w)-x=(w-y)(e-w)\). The second at \(d\) gives \(c_k(0)=I_k(d)\). Cancellation gives (B). The final equation counts precisely the terminal moves in (A).

## 3. The finite poles

Let
\[
 \mathcal R=\mathbb Q[y,(1-y)^{-1},(1-2y)^{-1}],\qquad
 \mathcal S=\mathcal R[w,(g-w)^{-1},(e-w)^{-1}].
\]
Induction in (B) gives \(a_k,b_k,c_k\in\mathcal S\) and \(b_k(0),c_k(0)\in\mathcal R\). Evaluation and differentiation at \(w=y,d\) stay in \(\mathcal R\) because
\[
\begin{array}{ll}
g-y=(1-y)(1-2y),& e-y=1-2y,\\
g-d=(1-2y)^2, & e-d=(1-y)(1-2y).
\end{array}
\]
A divided difference stays in \(\mathcal S\): put \(f=N/D\) with \(D\) a product of powers of \(g-w,e-w\) and divide \(N-f(s)D\) by the monic polynomial \(w-s\). If \(s=0\), use the separately known \(f(0)\in\mathcal R\) from (B). This is the actual rational value at \(0\) by (B), even though we did not invert \(D(0)\) in the coefficient ring. Thus \(F_k(x)\), expressed in \(y\), has finite poles only at \(y=1,\frac12\). In \(u=1/(1-y)\), the only possible finite poles are \(0,2\).

## 4. The pole bound at \(u=0\)

This point corresponds to \(y\to\infty\). The following estimates are for each fixed \(k\). Disks in \(w\) about \(y\) have radius \(\eta|y|\), and disks about \(d\) have radius \(\eta|y|^2\), with \(0<\eta<1/10\). All estimates below hold on every such fixed disk for sufficiently large complex \(|y|\). Derivatives use Cauchy estimates from a slightly larger disk of the same kind, and divided differences with the center use the derivative bound along the segment. Thus at every finite induction stage one can shrink radii by an arbitrarily small fixed amount.

On both disks \(a_k=O(1)\). Indeed \(x/(g-w)=O(1)\), and multiplying the derivative by \(1-w\) offsets its Cauchy scale. On the \(y\)-disk the bounds for the other functions are
\[
 b_k(w)=O(|y|^{k+1}),\qquad b_k(0)=O(|y|^{k+1}).
\tag{C}
\]
To prove these by induction, \(J_0=O(|y|^2)\), and the induction assumption on \(b_{k-1}\) and its value at \(0\) gives \(J_k=O(|y|^{k+2})\). The divided difference of \(wJ_k(w)\) about \(y\) has bound \(O(|y|^{k+2})\), and \(e-w\) and \(e\) each have size comparable to \(|y|\) in the corresponding formulas for \(b_k(w)\) and \(b_k(0)\).

On the \(d\)-disk, \(b_k(w)=O(|y|^k)\). Use the quotient with full denominator \(w(1-w)-x\), which there has size comparable to \(|y|^4\). At \(k=0\), \(J_0=O(|y|^2)\) on the \(d\)-disk and the numerator \(wJ_0-yJ_0(y)\) is \(O(|y|^4)\). For \(k\ge1\), the previous \(b_{k-1}\) and its derivative on the \(d\)-disk, together with (C) for its separate value \(b_{k-1}(0)\), give
\[
 J_k(w)=O(|y|^{k+1}),\qquad yJ_k(y)=O(|y|^{k+3}).
\]
Therefore the quotient is \(O(|y|^{k-1})\), sufficient to close the induction. The estimates use \(w\asymp |y|^2\) in absolute magnitude for the \(D_0\) term here.

Finally \(c_k(w)\) on the \(d\)-disk and \(c_k(0)\) are both \(O(|y|^{k+1})\). Indeed \(xD_0 b_k=O(|y|^{k+1})\) by the two bounds on \(b_k\); the induction hypothesis on \(c_{k-1}\) bounds \(x(c'_{k-1}-D_0 c_{k-1})\) by \(O(|y|^k)\) there. The divided difference of \(wI_k\) uses precisely the scale \(|y|^2\), yielding the claim for \(c_k\). The same bound is immediate for \(c_k(0)=I_k(d)\). Consequently \(\,F_k=O(|y|^{k+3})\), and its pole at \(u=0\) has order at most \(k+3\).

## 5. The exact pole at \(u=2\) and polynomial return

For each fixed \(k\ge1\), [Borga–Duchi–Slivken, Theorem 1.1, Eq. (1)](https://arxiv.org/pdf/1910.04813v2#page=2) gives
\[
 |\operatorname{ASq}(n,k)|\sim
 \frac{k!2^{k-5}}{(2k+1)!}\,n^{2k+1}4^n .
\]
For a power series with these coefficients, the corresponding radial divergence as \(x\) increases to \(1/4\) is \(k!2^{k-5}(1-4x)^{-(2k+2)}\). To see this directly, compare the infinite coefficient tail between \(1\pm\varepsilon\) times its asymptotic expression, and use \(\sum_{n\ge0} n^m z^n\sim m!/(1-z)^{m+1}\), which follows by applying \((z\partial_z)^m\) to the geometric series. The finite coefficient head is negligible. Since \(1-4x=(2-u)^2/u^2\), this proves that \(R_k(u)=x^{-k}F_k(x)\) has pole exactly \(4k+4\) at \(u=2\), with
\[
 \lim_{u\uparrow2} (2-u)^{4k+4}R_k(u)=k!2^{5k-1}.
\]

Also \(F_k\) vanishes to order at least \(k+4\) at \(u=1\) (equivalently at \(x=0\)). An internal point has strictly smaller and strictly larger points on each side. Take the extrema of the prefix strictly before it and the suffix strictly after it. They are four distinct external points, the first pair being left records and the second right records. Thus the minimum possible total length is \(k+4\). Because \(x=(u-1)/u^2\), the rational expression
\[
 P_k(u)=\frac{u^{k+3}(2-u)^{4k+4}}{8(u-1)^{k+4}}\,F_k((u-1)/u^2)
\]
has no finite poles. A rational function with no finite poles is a polynomial, and substitution gives the original display and \(P_k(2)=2^{4k-1}k!\). This establishes both all-budget requests in the paragraph surrounding Eq. (3).

## 6. Exact checks and explicit first new-budget example

The companion `borga_duchi_slivken_all_budgets_check.py` counts literal permutations through length 8 by four strict comparisons, independently runs the integer table (A) through length 21, and checks all five rational expressions (B) for \(0\le k\le4\) against the exact series through that length. It then verifies polynomial form and special value at \(2\) for \(1\le k\le4\). It computes
\[
\begin{aligned}
P_4(u)={}&9u^{16}+169u^{15}-1765u^{14}+2927u^{13}
 +20374u^{12}-109782u^{11}+230006u^{10}-221794u^9\\
 &+38083u^8+118897u^7-102545u^6-4633u^5
 +78014u^4-80792u^3+45024u^2-14160u+2016 .
\end{aligned}
\]
The exact finite checks validate the convention, the weighted rows and the symbolic formulas. Sections 1–5 prove the all-budget assertion.
