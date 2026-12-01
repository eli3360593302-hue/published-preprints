# algebraic generating function for circular vertical-strip diagrams

[Research question card](../../../problems/paths-and-posets/algebraic-generating-function-for-circular-vertical-strip-diagrams-214a4b01-5ca.md)

## Original problem

Find a closed formula or generating function for counts of circular vertical-strip diagrams of size n, beginning 1,9,65,449,3009,19721.

Labelled (rooted) circular area sequences of length n, each eligible outer corner may independently be marked strict or remain unmarked, no weak mark. Preserve actual labels, no rotation quotient, no same-polynomial quotient.

[Open Problem 15, p.12, after Corollary 14; Definition 2 fixes cyclic area sequences and p.10 defines outer corners.](https://arxiv.org/pdf/1705.10353v2#page=12)

## Result

**Local corner count.** For indices modulo $n$, put $a_i=h$. The usual arcs of row $i$ have lengths $1,\ldots,h$. An outer corner must be its first absent cell of length $h+1$, because its left-neighbor cell of length one less must be present; the main diagonal provides this neighbor when $h=0$. The allowed lengths of off-diagonal cells are $1,\ldots,n-1$, so no corner exists when $h=n-1$. For the other immediate subinterval the arc from $i+1$ to $i+h+1$ has length $h$, so the corner exists if and only if $a_{i+1}\ge h$, including the diagonal case $h=0$. This is exactly the outer-corner rule of AP p.10, including across the cyclic boundary. Each legal corner has the two weight choices $1,u$ independently. There is no off-diagonal cell at size one.

## Proof and verification

Primary source: Alexandersson–Panova, *LLT polynomials, chromatic quasisymmetric functions and graphs with cycles*, Discrete Math. 341 (2018), 3453–3482, [Open Problem 15 on p.12 of arXiv:1705.10353v2](https://arxiv.org/pdf/1705.10353v2#page=12). The exact object is a cyclically legal area sequence with labelled entries \(1,\ldots,n\) and any subset of its outer corners marked strict. One counts all labelled diagrams, as in the six published totals \(1,9,65,449,3009,19721\). The original asks for a closed formula or a generating function.

## Full answer

For \(n\ge1\), let \(V_n(u)\) count the same diagrams with weight \(u\) per strict mark. Put
\[
 \Delta=\Delta(x,u)=1-(2u+4)x+u^2x^2,
\]
and choose the formal square root with constant coefficient 1. Then
\[
 \boxed{\displaystyle
 \sum_{n\ge1}V_n(u)x^n
 =
 \frac{(1+u)x(1-ux)}{\Delta^{3/2}}
 +\frac{1-ux}{\sqrt\Delta}-1
 +\frac{x(u^2x-u-2)}{\Delta}.
 } \tag{1}
\]
Set \(u=1\) for the open problem. The next counts are \(V_7(1)=127105\) and \(V_8(1)=808705\). The \(u=0\) specialization recovers the source's unmarked counts.

## Proof

**Local corner count.** For indices modulo \(n\), put \(a_i=h\). The usual arcs of row \(i\) have lengths \(1,\ldots,h\). An outer corner must be its first absent cell of length \(h+1\), because its left-neighbor cell of length one less must be present; the main diagonal provides this neighbor when \(h=0\). The allowed lengths of off-diagonal cells are \(1,\ldots,n-1\), so no corner exists when \(h=n-1\). For the other immediate subinterval the arc from \(i+1\) to \(i+h+1\) has length \(h\), so the corner exists if and only if \(a_{i+1}\ge h\), including the diagonal case \(h=0\). This is exactly the outer-corner rule of AP p.10, including across the cyclic boundary. Each legal corner has the two weight choices \(1,u\) independently. There is no off-diagonal cell at size one.

Let \(z=1+u\). For \(m\ge1\), form an \(m\times m\) matrix \(M_m\) with indices \(h,j=0,\ldots,m-1\). A subdiagonal entry \(j=h-1\) is 1. An entry \(j\ge h\) in a row \(h<m-1\) is \(z\). The last diagonal entry is 1, and all other entries are zero. From the defining inequality \(a_{i+1}\ge a_i-1\) and the corner rule, with \(m=n\) the cyclic product of entries counts the decorations of the literal word. Thus
\[
 V_n(u)=\operatorname{tr}(M_n^n).
 \tag{2}
\]
The starting position remains label 1, so there is no division by orbit size, even for periodic sequences. The transfer only uses an \(m\)-state space for algebra; it is identified with the original size when \(m=n\).

**Uniform determinant.** Write \(D_m(x)=\det(I-xM_m)\). For comparison, \(P_m(x)\) denotes the determinant with the final diagonal of \(M_m\) also set to \(z\). In both determinants replace every original column \(j\ge1\) by column \(j\) minus its predecessor, leaving column 0 fixed. This is a determinant-one triangular operation. The result has superdiagonal \(-1\) and subdiagonal \(-x\). For \(P_m\) its first diagonal entry is \(1-zx\) and every later one is \(C=1-ux\). For \(D_m\) with \(m\ge2\) only the last diagonal changes, to 1. Hence
\[
 P_0=1,\qquad P_1=C-x,\qquad
 P_m=C P_{m-1}-xP_{m-2},\qquad
 D_m=P_{m-1}-xP_{m-2}\ (m\ge2),
\]
and \(D_1=1-x\) separately. Let \(s=\sqrt\Delta\) and \(r_\pm=(C\pm s)/2\). They satisfy \(r_++r_-=C\), \(r_+r_-=x\), \(r_+(0)=1\), \(r_-(0)=0\), and \(r_+-r_-=s\). The recurrence and its initial conditions give
\[
 P_m=\frac{(r_+-x)r_+^m-(r_--x)r_-^m}{s},
 \qquad
 D_m=\frac{r_+^m(1-r_-)^2-r_-^m(1-r_+)^2}{s}.
 \tag{3}
\]
For \(m\ge2\) the second expression follows using \(r_\pm-x=r_\pm(1-r_\mp)\); at \(m=1\) it equals \(1-x\) by \(r_+r_-=x\).

**Extract the moving diagonal.** Work in \(\mathbb Q[u][[x]]\). Set \(J=(1-r_-)^2/s\), a unit with constant term 1. In (3), \(r_-^m(1-r_+)^2/s\) has order at least \(m+2\), since \(r_-(0)=0\) and \(r_+(0)=1\). Therefore
\[
 \log D_m=m\log r_++\log J+O(x^{m+2}).
\]
For any finite matrix \(M\), \(-\log\det(I-xM)=\sum_{\ell\ge1}x^\ell\operatorname{tr}(M^\ell)/\ell\) formally. This follows by the determinant derivative and the geometric series of the resolvent, with both logarithms fixed at zero at \(x=0\). With \(m=n\) and \(E=x\,d/dx\), equation (2) now gives
\[
 \sum_{n\ge1} x^n V_n(u)=-E^2\log r_+-E\log J.
 \tag{4}
\]
This step keeps the exact \(n\)-dependent upper wall of the original object. Its root \(r_-\) term in (3) is negligible only at the extraction degree, and has not been discarded from any individual matrix.

For explicit simplification, differentiating \(r_+^2-Cr_++x=0\) gives
\[
 F:=-E\log r_+ = \frac{1+ux-s}{2s},\qquad
 EF=\frac{(1+u)x(1-ux)}{\Delta^{3/2}}.
\]
Because \(r_-=x/r_+\), \(E r_-=r_-(1+F)\), and \(1+F=(1-r_-)/s\). Hence
\[
 -E\log J = E\log s+\frac{2E r_-}{1-r_-}
          =\frac{x(u^2x-u-2)}{\Delta}+\frac{1-ux}{s}-1.
\]
Inserting both terms in (4) proves (1).

## Exact check and prior boundary

Independent finite replay CORESEARCH_27100_VERIFY.py enumerates the literal arc cells, tests both geometric predecessor cells of each possible outer corner, and counts every number of strict marks. It compares these coefficient polynomials on their full interpolation ranges for \(n\le8\) with the series in (1) and a separate calculation of the transfer trace. It also compares (1) and the trace through \(n=24\) at \(u=0,1,2,5,10\). There are 164 comparison panels. The check verifies the AP six original totals and the unmarked binomial formula at \(n\le8\). It is independent of the formal all-\(n\) justification.

The original ordinary small Schröder enumeration and the source's *unmarked* circular binomial count are prior results of different scope. Alexandersson–Linusson–Potka [arXiv:1903.01327, final remarks p.27](https://arxiv.org/pdf/1903.01327#page=27) explicitly leave open the circular Schröder enumeration. Searches of the exact prefix, authors and subsequent papers, GitHub/Lean and the complete OEIS prefix recovered no same marked formula; bilingual V4 returned PENDING. Formula (1) uses the legal geometric outer-corner criterion already checked in the different AP Q23 task #27096. Counting advances each legal circle once by the labelled transfer (2), with the missing mark in state \(n-1\) retained by the last diagonal correction in (3).
