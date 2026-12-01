# A convex combination of slices containing a ccs Δ-point has maximal Kuratowski measure

[Research question card](../../../problems/graphs-and-geometry/a-convex-combination-of-slices-containing-a-ccs-point-has-maximal-kuratowski-measure-a4ce6b9a-ada.md)

## Original problem

For arbitrary Banach space X and finite convex combination C of slices of B_X containing a ccs Δ-point x∈S_X, is the Kuratowski noncompactness α(C)=2?

Every positive-weight slice in the original combination, original Banach norm, original definition of ccs Δ. Real or complex.

[VoR p.58 Question 7.15, with §6 on Kuratowski noncompactness; author v1 Q7.14 and Proposition 6.10](https://doi.org/10.4064/dm230728-21-3)

## Result

An affirmative answer for both scalar fields and every original finite convex combination with positive weights. Such a combination contains an infinite sequence with all pairwise distances greater than $2-\varepsilon$ for every $\varepsilon>0$.

## Proof and verification

Martín, Perreau and Rueda Zoca, *Diametral notions for elements of the unit ball of a Banach space*, Dissertationes Mathematicae 594 (2024), [DOI](https://doi.org/10.4064/dm230728-21-3), printed p.58 Question 7.15; [arXiv:2301.04433v1 Question 7.14](https://arxiv.org/html/2301.04433#S7).

Scope: An affirmative answer for both scalar fields and every original finite convex combination with positive weights. Such a combination contains an infinite sequence with all pairwise distances greater than \(2-\varepsilon\) for every \(\varepsilon>0\).

Let \(X\) be a Banach space and let \(C=\sum_{i=1}^k\lambda_i S_i\) be the given combination of slices of \(B_X\), with \(\lambda_i>0\) and sum 1. Let \(x\in C\cap S_X\) be a ccs \(\Delta\)-point, so that the supremum of the distance from \(x\) in any convex combination of slices containing \(x\) is 2. Fix an actual decomposition \(x=\sum_i\lambda_i x_i\) with \(x_i\in S_i\). Use the notation
\[
 S_i=\{z\in B_X:\operatorname{Re} f_i(z)>\theta_i\},\qquad
 f_i\in S_{X^*}.
\]
If a slice was given as the whole ball, it has this description with any norm-one functional and \(\theta_i<-1\). Since \(x_i\in S_i\), the numbers
\[
 \lambda_*=\min_i\lambda_i,\qquad
 d=\min\{1/2,\ \tfrac14\min_i(\operatorname{Re} f_i(x_i)-\theta_i)\}
\]
are positive.

Fix \(0<\varepsilon<1\) and set \(A=12/\varepsilon\). Set \(\eta_j=(\lambda_* d/A)2^{-j}\). We inductively choose \(y_j\in C\) and \(g_j\in S_{X^*}\) satisfying
\[
 \operatorname{Re} g_j(x-y_j)>2-\eta_j
\tag{1}
\]
and with \(y_j\) pairwise at distance greater than \(2-\varepsilon\). For \(j=1\), (1) is the defining property of \(x\) followed by Hahn–Banach. For any later stage assume the choices for \(j\le n\). By (1) and the unit ball bounds,
\[
 \operatorname{Re} g_j(y_j)<-1+\eta_j,\qquad
 0\le 1-\operatorname{Re}g_j(x)<\eta_j.
\tag{2}
\]
Positivity of the \(\lambda_i\) and the decomposition of \(x\) now give
\[
 0\le 1-\operatorname{Re}g_j(x_i)
 \le \eta_j/\lambda_*,\qquad
 A\sum_{j\le n}\bigl(1-\operatorname{Re}g_j(x_i)\bigr)<d.
\tag{3}
\]

For each \(i\), replace the original slice with the following single slice:
\[
 F_i=f_i+A\sum_{j\le n}g_j,\qquad
 T_i=\{z\in B_X:\operatorname{Re} F_i(z)>
                         \operatorname{Re}F_i(x_i)-d\}.
\tag{4}
\]
This contains \(x_i\) and is given by a strict linear inequality with threshold below the supremum. For \(n\ge1\), (3) implies \(\operatorname{Re}F_i(x_i)\ge -1+An-d>0\), so \(F_i\ne0\). Thus it has the usual normalized slice form as well.

For \(z\in T_i\), since each \(\operatorname{Re}g_j(z)\le1\), (3)–(4) yield
\[
 \operatorname{Re}f_i(z)>
 \operatorname{Re}f_i(x_i)-2d>\theta_i .
\]
Also
\[
 A\sum_{j\le n}\bigl(1-\operatorname{Re}g_j(z)\bigr)
 < \operatorname{Re}f_i(z)-\operatorname{Re}f_i(x_i)+2d
 \le 3 .
\tag{5}
\]
All summands in (5) are nonnegative. Hence \(T_i\subset S_i\) and \(\operatorname{Re}g_j(z)>1-\varepsilon/4\) on \(T_i\) for all \(j\le n\).

The new convex combination \(C_n=\sum_i\lambda_i T_i\) still contains \(x\) using the same \(x_i\), and \(C_n\subset C\). Apply the ccs \(\Delta\)-condition of \(x\) to choose \(y_{n+1}\in C_n\) with \(\|x-y_{n+1}\|>2-\eta_{n+1}\); take a corresponding \(g_{n+1}\) by Hahn–Banach. Since \(\operatorname{Re}g_j(y_{n+1})>1-\varepsilon/4\) for \(j\le n\), (2) gives
\[
 \|y_{n+1}-y_j\|\ \ge
 \operatorname{Re}g_j(y_{n+1}-y_j)>
 2-\varepsilon/4-\eta_j>2-\varepsilon ,
\]
where \(\eta_j<\varepsilon/4\) by its definition. This closes the induction. No finite cover of \(C\) by subsets of diameter at most \(2-\varepsilon\) can contain this sequence. Since \(C\subset B_X\), its Kuratowski measure of noncompactness is exactly 2.

The near-norming conversion uses the fixed slice slack at each actual \(x_i\). A sum of summably small norming errors preserves that slack and allows one slice (4) to replace all the desired constraints. The source's ccw result (arXiv v1 Proposition 6.10) instead uses relatively weakly open intersections. Its hypothesis of ccw \(\Delta\) is stronger than the present hypothesis, and the source leaves the ccs case open in §7. The original journal and author sources, [Cobollo et al. 2309.03610](https://arxiv.org/abs/2309.03610), [Lee–Roldán–Tag 2410.04706](https://arxiv.org/abs/2410.04706), [López-Pérez–Martínez Vañó–Rueda Zoca 2510.15461](https://arxiv.org/abs/2510.15461), [Guerrero-Viu–Markowicz 2607.01875](https://arxiv.org/abs/2607.01875) and [Guerrero-Viu–Martín–Rueda Zoca 2607.04370](https://arxiv.org/abs/2607.04370), authors' publication lists, indexed GitHub/Lean and native commit, issue/PR and repository searches were checked without finding full-scope prior coverage. Unauthenticated code search did not return native results.
