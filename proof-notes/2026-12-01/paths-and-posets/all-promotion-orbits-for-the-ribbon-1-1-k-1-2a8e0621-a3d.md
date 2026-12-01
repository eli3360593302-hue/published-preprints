# All promotion orbits for the ribbon (1,1,k,1)

[Research question card](../../../problems/paths-and-posets/all-promotion-orbits-for-the-ribbon-1-1-k-1-2a8e0621-a3d.md)

## Original problem

For every k≥1, the order of ordinary jeu-de-taquin promotion as a permutation of all standard Young tableaux of the four-row ribbon with consecutive row lengths (1,1,k,1) is the coefficient of x^k in x(1+16x−19x²+10x³−2x⁴)/(1−x)^4.

Original connected skew border-strip shape; standard entries [k+3]. Promotion convention from §2.1 (inverting it preserves the requested order).

[Arkiv for Matematik 59 (2021), §6 p.272 displayed ordinary generating function for global promotion order on SYTR(1,1,k,1); arXiv:2007.10478v1 §6](https://archive.intlpress.com/site/pub/files/_fulltext/journals/arkiv/2021/0059/0002/ARKIV-2021-0059-0002-a001.pdf#page=26)

## Result

**Scope and result.** For every $k\ge 2$, promotion has $\binom{k}{2}$ orbits of length $k+2$ and one orbit of length $k^2+k-1$. It follows that the exact order is $(k+2)(k^2+k-1)$. For $k=1$, the shape is a single column with one fixed tableau, so the order is 1. This proves the original generating function and additionally specifies every orbit size.

## Proof and verification

Original problem: [Alexandersson–Kantarcı Oğuz–Linusson, Ark. Mat. 59 (2021), §6, p.272](https://archive.intlpress.com/site/pub/files/_fulltext/journals/arkiv/2021/0059/0002/ARKIV-2021-0059-0002-a001.pdf#page=26) conjectures the ordinary generating function
\[
\frac{x(1+16x-19x^2+10x^3-2x^4)}{(1-x)^4}
\]
for the order of promotion on all standard ribbon tableaux with consecutive row lengths \((1,1,k,1)\), indexed by \(k\ge1\). The authors tested \(k\le15\). Section 5 defines the row order and §2.1 the forward slide convention. The exact same conjecture also occurs in [arXiv:2007.10478v1, §6](https://arxiv.org/pdf/2007.10478#page=21).

**Scope and result.** For every \(k\ge 2\), promotion has \(\binom{k}{2}\) orbits of length \(k+2\) and one orbit of length \(k^2+k-1\). It follows that the exact order is \((k+2)(k^2+k-1)\). For \(k=1\), the shape is a single column with one fixed tableau, so the order is 1. This proves the original generating function and additionally specifies every orbit size.

## 1. Geometry and the first return

Let \(n=k+3\) and suppose \(k\ge2\), so \(n\ge5\). In the third row of this ribbon use columns \(1,\ldots,k\). Then each of the top two singleton rows is at column \(k\), while the bottom singleton is at column 1. Indeed, a connected skew diagram with no \(2\times2\) has adjacent row intervals overlapping in exactly one column, where the upper row's leftmost cell meets the lower row's rightmost cell. Its strict row and column directions therefore agree with those used in §5 of the source.

Write \(a,b,z\) for the labels of the first, second and fourth rows, respectively, and \(R_1<\cdots<R_k\) for the increasing list of the remaining labels in row 3. The exact tableau constraints are
\[
a<b<R_k,\qquad R_1<z.
\]
Promotion removes label \(1\), slides the smaller right/below neighbor into the hole until it reaches an outer corner, decrements the surviving labels, and puts \(n\) in the hole. There are two cases.

- If \(a=1\), the hole descends along column \(k\) through \(b\) and \(R_k\). At the end the singleton entries are \((b-1,R_k-1,z-1)\).
- If \(a>1\), label 1 is \(R_1\). The right/below comparison at that first cell is between \(R_2\) and \(z\). The hole either exits below into the singleton, giving \((a-1,b-1,n)\), or moves right and stays in the third row, giving \((a-1,b-1,z-1)\). The exit below occurs exactly when \(z<R_2\).

In particular every orbit meets \(a=1\), since \(a\) decreases by one at each step until it reaches 1. For a state with \(a=1\) record only the ordered pair \((b,z)\). Its allowed range is \(2\le b\le n-1,\ 3\le z\le n,\ b\ne z\), except \((2,3)\) and \((n-1,n)\). The range follows directly from \(b<R_k\) and \(R_1<z\): \(z=2\) would leave no smaller available label after removing \(1\); \(z=3\) excludes \(b=2\); \(b=n-1\) needs \(n\) in the long row. No further exclusions arise since there are \(k\ge2\) long-row entries.

From \(a=1\), the first step sends the top singleton to \(b-1\). Every subsequent step up to its next return to 1 decreases the first two singleton labels by one. The first return thus has cost \(b-1\) literal promotions. Immediately after the initial step the first two singleton labels are \(b-1\) and \(n-1-\mathbf{1}_{z=n}\), and the bottom singleton has value \(z-1\). There are \(b-2\) further steps.

Before one of those further steps the bottom value decreases by one, except that it resets to \(n\) if it is less than \(R_2\). Since \(R_1=1\), this reset occurs precisely when all labels between \(1\) and the bottom value, exclusive, are among the two upper singleton labels. In the three relative positions of the bottom value (below both, between them, above both), the reset thresholds are therefore \(2,3,4\), respectively. As long as there is no reset, all three singletons decrease together and their relative order stays fixed.

- If \(z<b\), the bottom label is below the two upper singleton labels just after the initial step. It resets at the \((z-2)\)-nd further step. The remaining \(b-z\) steps then decrease it from \(n\). Since \(b-z\le n-4\), the final value is at least 4 and there is no second reset, which would require one more step from 4. The new bottom value is \(n-b+z\).
- If \(b<z<n\), the bottom label falls between the other two immediately after the initial step. With no reset the final value would be \(z-b+1\), so its threshold 3 is used in a step only when \(z=b+1\). That reset takes place on the last step. If \(b=2\), the omitted pair \((2,3)\) excludes the zero-step exception.
- If \(z=n\), the bottom label is now above both others. Without resetting it would end at \(n-b+1\), at least 3 because \(b\le n-2\). A reset at threshold 4 occurs only when \(b=n-2\), and it is on the last step.

Combining these calculations, the actual first-return permutation \(F\) on the section \(a=1\) is
\[
F(b,z)=
\begin{cases}
(n+1-b,n-b+z), &z<b,\\
(n+1-b,z-b+1), &b+1<z<n,\\
(n+1-b,n), &z=b+1<n,\\
(n-b,n-b+1), &z=n,\ b<n-2,\\
(2,n), &z=n,\ b=n-2.
\end{cases}
\tag{1}
\]

## 2. The two kinds of orbits

Consider all pairs with \(z=n\) or \(z=b+1\). By the range of the section these consist of \(A_b=(b,n)\) for \(2\le b\le n-2\) and \(B_b=(b,b+1)\) for \(3\le b\le n-2\). For \(2\le b<n-2\), (1) sends \(A_b\) to \(B_{n-b}\) and then to \(A_{b+1}\); it sends \(A_{n-2}\) to \(A_2\). Thus they form exactly one cycle of the section. Summing its return costs gives the literal promotion length
\[
L=\sum_{b=2}^{n-2}(b-1)+\sum_{b=3}^{n-2}(b-1)
=(n-2)(n-3)-1=k^2+k-1.
\]

Every other pair is in one of the first two cases of (1), which are exchanged by \(F\) and are mutual inverses. For example, when \(z<b\), the new pair \((u,v)=(n+1-b,n-b+z)\) satisfies \(u+1<v<n\), because \(z\ge3\) and \(z\le b-1\). In the other direction \(b+1<z<n\) gives \(z-b+1<n+1-b\). These pairs give two-cycles of \(F\) with cost \((b-1)+(n+1-b-1)=n-1=k+2\). Counting their first cases \(3\le z<b\le n-1\) gives exactly \(\binom{n-3}{2}=\binom{k}{2}\) such cycles.

Every promotion orbit corresponds to one first-return cycle, and its exact period is the sum of its successive positive return costs. In particular it cannot return to its initial section state earlier than that sum. The two sizes are coprime, because \(L=n^2-5n+5\equiv1\pmod{n-1}\). Both sizes occur for \(k\ge2\). The full action has order \(L(n-1)=(k+2)(k^2+k-1)\). Its ordinary generating function follows from
\[
\sum_{k\ge1}(k^3+3k^2+k-2)x^k-2x
=\frac{x(1+16x-19x^2+10x^3-2x^4)}{(1-x)^4}.
\]
Here the subtraction implements the single-column case \(k=1\).

In the notation of AKOL §5, the orbit description also gives a bicyclic sieving polynomial for \(k\ge2\):
\[
\bigl(\operatorname{SYTR}(1,1,k,1),\
\langle\partial^{\,k+2}\rangle\times\langle\partial^{\,L}\rangle,\
[L]_q+\tbinom{k}{2}[k+2]_t\bigr).
\]
The generators act together by their indicated powers of \(\partial\). Coprimality makes the first generator a complete rotation on the unique \(L\)-orbit and trivial on the short orbits. The second is trivial on the \(L\)-orbit and a complete rotation on each short orbit. The two \(q\)-integers therefore give the corresponding fixed counts at roots of their respective orders.

## 3. Replay and source comparison

The companion CORESEARCH_27187_CHECK.py constructs each original skew cell and applies literal slides using only right and below coordinates, independently of (1). It exhausts the allowed singleton labels, checks every first return and its cost, and computes the entire orbit length multiset and the order from those cellwise slides. The default run covered 246,051 tableaux at widths \(1\le k\le36\), including the original \(k\le15\) check.

The original Theorem 44 obtains a period classification for the different three-row ribbon. Its use of visits to the top entry 1 is the same reduction to a section; the five return cases, the exceptional long cycle and the resulting length are computed here for the original four-row conjecture. Exact title, phrase, first-values, author pages, arXiv, GitHub and Lean checks found no published all-width analysis for this four-row shape in the inspected results. Pierson Conjecture 1.2.1 asks about eventual divisor bounds for individual orbits of stable straight shapes, a different original domain and target.
