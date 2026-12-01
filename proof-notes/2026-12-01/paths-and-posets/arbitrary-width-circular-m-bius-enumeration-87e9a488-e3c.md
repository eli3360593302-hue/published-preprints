# arbitrary-width circular Möbius enumeration

[Research question card](../../../problems/paths-and-posets/arbitrary-width-circular-m-bius-enumeration-87e9a488-e3c.md)

## Original problem

Derive analogous enumeration expressions for the subset CMP(n,w) of CDP(n,w) cut out by the complementary-half condition b_i=1-b_(n+i) from (4), now for arbitrary width w.

Every n,w>=1, original labelled cyclic area sequences, original binary boundary words with n east and n north steps and last bit 1. All admissible positions within the strip are counted; no uniqueness of starting placement assumed for arbitrary width.

[Published §9 third paragraph p.30 and exact Möbius restriction (4) from Section 2.2.](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i4p16/pdf/#page=30)

## Result

Let $U_\ell,D_\ell$ have a 1 for an allowed increasing or decreasing step, respectively. The count in the layer is $\operatorname{tr}(A_\ell^{n-1}U_\ell R_\ell)$. Conjugating by $R_\ell$ exchanges $U_\ell,D_\ell$, leaves $A_\ell$ fixed and preserves trace. Since $A_\ell=U_\ell+D_\ell$, this gives half the trace in (1). The vectors with coordinates $\sin(\pi jt/(\ell+1))$, $t=1,\ldots,\ell$, are an eigenbasis for $A_\ell$ by the sine sum formula and the two zero boundary values. Reflection multiplies vector $j$ by $(-1)^{j+1}$. Each length $1,\ldots,w$ occurs for two distinct $C$, and $w+1$ occurs for $C=w+2$ only. Summing gives (2).

## Proof and verification

Primary source: Alexandersson–Linusson–Potka, *The Cyclic Sieving Phenomenon on Circular Dyck Paths*, EJC 26(4) #P4.16, [§9 third paragraph p.30](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i4p16/pdf/#page=30) and [§2.2 restriction (4), p.9](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i4p16/pdf/#page=9). They propose enumerating \(\mathrm{CMP}(n,w)\) for all widths from the circular area sequences with complementary halves. The square §2.2 also prescribes that the middle east step end on a particular vertical line. We count all placements allowed by (4), refine by each placement parameter, and thereby give the count with the vertical line prescribed. The interpretations differ even on a square.

## Exact unweighted answer

For \(\ell\ge1\), let \(A_\ell\) be the adjacency matrix of the undirected path on vertices \(1,\ldots,\ell\), \(R_\ell\) its reflection matrix, and put
\[
 c_\ell(n)=\frac12\operatorname{tr}(A_\ell^n R_\ell)
   =\frac12\sum_{j=1}^{\ell}(-1)^{j+1}
       \left(2\cos\frac{\pi j}{\ell+1}\right)^n,\quad n\ge1.
 \tag{1}
\]
The number of labelled paths in \(\mathrm{CDP}(n,w)\) satisfying the literal (4) is
\[
 \boxed{\displaystyle 2\sum_{\ell=1}^{w}c_\ell(n)+c_{w+1}(n).} \tag{2}
\]
There is a single \(c_\ell(n)\) for each admissible height sum \(C\) with \(\ell=\min(C-1,2w+3-C)\) and \(2\le C\le 2w+2\). If the complementary halves reflect across the middle of the actual width band, the count is \(c_{w+1}(n)\). Requiring the first half's final vertex to lie on any prescribed line \(x=h\) selects precisely \(C=2h-n\), with count zero if \(C\) is out of range.

## Geometry and proof

Use the original area coordinates \(0\le a_i\le w-1\) and \(a_{i+1}\le a_i+1\) cyclically. With \(a_0=a_n\) and \(z_i=1+a_{i-1}-a_i\), the boundary word \(b=0^{z_1}1\cdots0^{z_n}1\) starts at \((j,0)\) with \(j=w-a_n\), and ends at \((j+n,n)\). The height \(H=x-y\) stays in \(1\le H\le w+1\); after north step \(i\) it equals \(w-a_i\). Conversely every balanced path in the band with last step north reconstructs these values and word. This is the same encoding used by ALP's major count even when \(n\ne w\), since \(\sum_i z_i=n\).

Let \(u=b_1\cdots b_n\), so \(b=u\bar u\) by (4). We have \(u_n=0\), because \(b_{2n}=1\). Denote the heights along \(u\) by \(h_0,\ldots,h_n\), with \(h_0=j\) and \(h_n=e\); set \(C=j+e\). At position \(i\) of the complementary half the height is \(C-h_i\). The two band constraints are exactly
\[
 h_i\in [1,w+1]\cap[C-(w+1),C-1]=:[L_C,U_C].
\]
The interval has \(\ell(C)=\min(C-1,2w+3-C)\) integer points and reflection across \(C/2\) interchanges its endpoints. Translate to \([1,\ell]\). The first half is now an \(n\)-step walk whose endpoint reflects its start and whose final step increases \(H\). Any such half-walk gives an original path by translating back and reflecting to add the second half. This half ends by decreasing from \(j+1\) to \(j\), so \(j\le w\); the labelled cut reconstructs uniquely. If \(u\) has \(E\) east steps then \(e=j+2E-n\), so the halfway \(x\)-coordinate \(j+E\) equals \((C+n)/2\).

Let \(U_\ell,D_\ell\) have a 1 for an allowed increasing or decreasing step, respectively. The count in the layer is \(\operatorname{tr}(A_\ell^{n-1}U_\ell R_\ell)\). Conjugating by \(R_\ell\) exchanges \(U_\ell,D_\ell\), leaves \(A_\ell\) fixed and preserves trace. Since \(A_\ell=U_\ell+D_\ell\), this gives half the trace in (1). The vectors with coordinates \(\sin(\pi jt/(\ell+1))\), \(t=1,\ldots,\ell\), are an eigenbasis for \(A_\ell\) by the sine sum formula and the two zero boundary values. Reflection multiplies vector \(j\) by \((-1)^{j+1}\). Each length \(1,\ldots,w\) occurs for two distinct \(C\), and \(w+1\) occurs for \(C=w+2\) only. Summing gives (2).

For the published square convention \(w=n\) and midpoint \(x=n+1\), one gets \(C=n+2\). Every binary first half ending 0 has exactly one placement: start at \(j=n+1-E\) where \(E\) is its number of east steps. Its height is bounded below by \(j-(n-E)=1\) and above by \(j+E=n+1\), so the reflected half also fits. This layer gives the old \(2^{n-1}\) count. The vertical-line constraint does not follow from (4) alone: for \(n=w=3\), the word \(010101\) works at \(j=1,2,3\), encoding the three constant area sequences. Only \(j=2\) puts its midpoint at \(x=4\). The totals at size three are six for (4) alone and four with the old midpoint convention.

## Exact major-index enumeration

For a translated layer of size \(\ell\), the following positive transfer computes the full \(q\)-polynomial \(c_\ell(n;q)\). Run a nearest-neighbor \(n\)-step walk from \(t\in[1,\ell]\) to \(\ell+1-t\), keep the previous bit, and require the last bit to be 0. In a transition from the bit at position \(i\) to the bit at position \(i+1\) of \(u\), \(10\) gets \(q^i\), \(01\) gets \(q^{n+i}\), and repeats get 1. The first step has weight 1. Sum over all \(t\). A descent at \(i\) of \(u\) contributes \(i\) to \(\operatorname{maj}(b)\), and an ascent at \(i\) corresponds to a descent at \(n+i\) in the complementary half. The boundary at \(n\) has \(u_n=0\), hence no descent. Thus the transfer preserves the exact binary-word major index. Formula (2) with \(c_\ell(n;q)\) gives the full polynomial, and a single layer gives the corresponding prescribed midpoint polynomial.

An alternative double Gaussian expression uses \(K_{\mu,\lambda}^{\ell}(X,Q)\), the bounded-path polynomial of Krattenthaler–Mohanty [Theorem 1, equation (1.2)](https://www.mat.univie.ac.at/~kratt/artikel/lattice.pdf#page=2), in the band \(-\ell\le y-x\le-1\) for \(\ell\ge2\). The variables \(X,Q\) mark linear descents and major index. Set \(K=0\) when an endpoint is outside the band or one coordinate decreases. Define \(E_{\mu,\lambda}=K_{\mu,\lambda}^{\ell}-K_{\mu,\lambda-(0,1)}^{\ell}\). For positive path length this is exactly the east-ending polynomial, since a final north step can be removed without changing either statistic, and its restored edge stays in the band.

For \(n\ge2\) and each \(t\in[1,\ell]\), set \(s=\ell+1-t\). Take \(D=(n-s+t)/2\). Unless \(D\) is integral in \([0,n-1]\), there is no admissible walk from this starting vertex. Otherwise put \(\mu=(t,0)\), \(\lambda=(t+n-D,D)\), \(X=q^n\), \(Q=q^2\). The contribution for \(t\) is
\[
 q^{-D}
 \left(q^{-n}E_{\mu,\lambda}(X,Q)
       +(1-q^{-n})E_{\mu+(1,0),\lambda}(QX,Q)\right).
 \tag{3}
\]
Indeed, \(\sum_{i:\,01}i-\operatorname{maj}(u)=\sum_{i=1}^{n-1}i(u_{i+1}-u_i)=-D\) since \(u_n=0\). Also \(\#01=\operatorname{des}(u)-u_1\). Hence the weight in \(b\) is \(q^{-D-nu_1} X^{\operatorname{des}(u)}Q^{\operatorname{maj}(u)}\). In the east-first subset, remove that step. It erases no descent and subtracts \(\operatorname{des}(u)\) from the major index, giving the second \(E\) with \(QX\). First and last edges are distinct when \(n\ge2\). Subtract that subset from the general east-ending \(E\) to get north-first, weighted by \(q^{-n}\), and add east-first back with weight 1. This proves (3), including cancellation of any apparent negative powers. For \(\ell=1\) all \(n\ge1\) counts vanish. For \(n=1\) the only possible half is a single increasing step, with weight 1, and its reflection endpoints exist precisely when \(\ell\) is even.

## Validation and prior boundary

CORESEARCH_27113_VERIFY.py independently scans cyclic area sequences, builds \(b\), and tests (4) verbatim. It compares 640 full \(C\)-layer major polynomials over 64 pairs \(1\le n,w\le8\) against the half-transfer and half-trace. It checks 80 half-layer polynomials against (3), using a separate Gaussian recurrence. The square midpoint and total distinction at \(n=w=3\) is replayed separately. The all-domain proof does not depend on these checks.

ALP's square singleton-placement count and major polynomial are prior results, reiterated for the square in Potka's doctoral thesis (KTH, 2020, pp.43–44). KM Theorem 1 supplies the bounded linear half-path enumerator. It neither imposes complementary halves nor sums their legal middle heights. The exact source, successors, author pages, width variants, GitHub and Lean were checked; no same arbitrary-width result surfaced. Bilingual V4 returned UNAVAILABLE. The balanced word and chronological major statistic from #27107 have been reused with a different original constraint. The new step is enforcing both halves in one half-walk through the linear reflection \(h\mapsto C-h\), keeping each labelled placement.
