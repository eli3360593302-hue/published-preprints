# Fixed Fréchet means and nonconvergent inductive discrepancy on a tripod

[Research question card](../../../problems/graphs-and-geometry/fixed-fr-chet-means-and-nonconvergent-inductive-discrepancy-on-a-tripod-88b935cb-37a.md)

## Original problem

Let (H,d) be any Hadamard space and let (x_n)_{n\in\mathbb N} be any sequence in H. For x,y\in H, write x\oplus_t y for the point at parameter t\in[0,1] on their unique minimal geodesic; define the inductive means by S_1=x_1 and S_{n+1}=S_n\oplus_{1/(n+1)}x_{n+1} for every n\geq1, and define the Fréchet mean b_n=\operatorname*{argmin}_{z\in H} n^{-1}\sum_{k=1}^n d(x_k,z)^2 for every n\geq1. Although S_n and b_n need not coincide in general, must d(S_n,b_n)\to0 as n\to\infty for every such sequence?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 2, Heteroscedastic Laws of Large Numbers; quote: "However, it is an open problem whether d(Sn, bn) → 0 for general sequences of points (xn)n∈N."](https://arxiv.org/abs/2307.06057)

## Result

Fixed Fréchet means and nonconvergent inductive discrepancy on a tripod.

Take a metric tripod by gluing three unit intervals at a shared endpoint $o$, with outer leaves $A,B,C$. Equip it with path-length distance. It is a compact real tree, thus a complete geodesic CAT(0) space. The CAT(0) property follows from the tree triangle comparison: each geodesic triangle is a tripod, obtained from its edge paths by identifying the common initial subpaths, and distances between triangle side points do not exceed those in its Euclidean comparison triangle.

## Proof and verification

**Scope.** strict counterexample to the deterministic sequence question in Köstenberger–Stark, [arXiv:2307.06057v2 §2, paragraph before Theorem 1](https://arxiv.org/html/2307.06057v2#S2), asking whether \(d(S_n,b_n)\to0\) for every sequence in any Hadamard space. Uses a single compact tree and samples taking exactly three possible values. Its empirical Fréchet barycenter is the same point at all times \(n\ge3\), yet the inductive distance to it tends to \(1/9\) along a subsequence. The separate non-i.i.d. hypotheses of #12414 are outside this result.

## Counterexample

Take a metric tripod by gluing three unit intervals at a shared endpoint \(o\), with outer leaves \(A,B,C\). Equip it with path-length distance. It is a compact real tree, thus a complete geodesic CAT(0) space. The CAT(0) property follows from the tree triangle comparison: each geodesic triangle is a tripod, obtained from its edge paths by identifying the common initial subpaths, and distances between triangle side points do not exceed those in its Euclidean comparison triangle.

Set \(m_1=1\), \(N_1=3\). The first stage is \(ABC\). For \(j\ge2\), put \(m_j=N_{j-1}/3\) and append the stage \(A^{m_j}B^{m_j}C^{m_j}\), where a power denotes repetitions. Let \(N_j=N_{j-1}+3m_j=2N_{j-1}\) be the number of samples after stage \(j\). All \(m_j\) are positive integers since each stage completes equal numbers from each branch.

## Every empirical barycenter after time 3 is the origin

For a prefix of length \(n\), let \(P_F\) be the empirical proportion at a leaf \(F\). At distance \(r\in[0,1]\) down \(F\)'s branch its average squared distance to the sample is
\[
 P_F(1-r)^2+(1-P_F)(1+r)^2
 =1+r^2+2(1-2P_F)r .
\]
Thus \(o\) is the unique empirical barycenter whenever all three proportions are at most \(1/2\).

At the beginning of any stage \(j\ge2\) each leaf has \(m_j\) previous observations. In its first block, after \(0\le t\le m_j\) new observations the largest count is \(m_j+t\) and \(2(m_j+t)\le3m_j+t\), the total sample count. In its second or third block the largest count is at most \(2m_j\) and the total count is at least \(4m_j\). The first completed stage is balanced as well. Consequently \(b_n=o\) for every \(n\ge3\).

## Inductive survivor recurrence

For \(n\ge1\) write \(U_n=n\,d(S_n,o)\) and associate it with the branch containing \(S_n\) when \(U_n>0\). On that branch use the radial coordinate, and on the path to a different new leaf use the signed radial coordinate, positive on the prior branch and negative on the new leaf's branch. The update by geodesic parameter \(1/(n+1)\) averages \(U_n/n\) with \(+1\) for the same branch, or with \(-1\) for a new branch. In the first case the next scaled radius is \(U_n+1\). In the second it is \(|U_n-1|\), switches branch if \(U_n<1\), and vanishes if \(U_n=1\). From the origin the update creates scaled radius \(1\) on the new branch. In particular, all scaled radii in this example are integers.

At the first stage end, \(S_3\) lies on branch \(C\) with \(U_3=1\). At a later stage start denote its scaled radius by \(u\) and suppose it lies on \(C\) or is \(o\), with \(0\le u\le m_j\). After \(A^{m_j}\), its radius is \(m_j-u\) on \(A\) or zero. After \(B^{m_j}\) it is \(u\) on \(B\) or zero. After \(C^{m_j}\) it is \(m_j-u\) on \(C\) or zero. This confirms the stage-start supposition by induction, since \(m_2=1\) and subsequent block lengths increase.

Put \(r_j=U_{N_j}/N_j\). For \(j\ge2\) the recurrence gives
\[
 r_j=\frac{m_j-U_{N_{j-1}}}{2N_{j-1}}
     =\frac16-\frac12r_{j-1}.
\]
Thus \(r_j-1/9=-\tfrac12(r_{j-1}-1/9)\), so \(d(S_{N_j},b_{N_j})=r_j\to1/9\). This contradicts the original universal convergence assertion.

## Nearest work and scope

- [Köstenberger–Stark v2 §§2 and 4](https://arxiv.org/html/2307.06057v2) poses the unrestricted deterministic question explicitly at §2, Lemma 2 has the additional convergence hypothesis \(x_n\to x\), and §4's resampling scheme changes the input order. The authors' [2025 Journal of Multivariate Analysis DOI 10.1016/j.jmva.2025.105469](https://doi.org/10.1016/j.jmva.2025.105469) metadata and readable abstract and results preview were checked; the exact original question is pinned to arXiv v2. Full publisher paywalled text was not used.
- [Basrak, Limit Theorems for the Inductive Mean on Metric Trees, 2010, §2 Theorem 1 and proof](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/02B7B57301B820993FC81BBF3EB179FF/S0021900200007427a.pdf/limit-theorems-for-the-inductive-mean-on-metric-trees.pdf) uses scaled tripod coordinates and the Lindley recursion in an i.i.d. model. This is the closest prior local update mechanism. The equal-length blocks here grow with elapsed sample size and the sample is deterministic. Securing the prefix majority cap and simultaneously a nonzero stage-end recurrence is the extra step. [Lim–Pálfia, Weighted deterministic walks, BLMS 46 (2014), Theorem 3.4](https://doi.org/10.1112/blms/bdu053) treats periodic walks in the application cited by the source, and the block schedule here is nonperiodic.
- Native GitHub PR search by authors, title and identifier found [lance-graph PR #286](https://github.com/AdaWorldAPI/lance-graph/pull/286), a simulation of original Theorem 1 for heteroscedastic SPD samples. It is unrelated to this deterministic counterexample. Scoped arXiv, publisher, author and open-problem searches did not find the same target settled.
