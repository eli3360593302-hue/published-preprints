# The original Veeorg ladder molecule is super Δ and fails super Daugavet

[Research question card](../../../problems/graphs-and-geometry/the-original-veeorg-ladder-molecule-is-super-and-fails-super-daugavet-4ef3d0c5-ce9.md)

## Original problem

Determine whether the distinguished molecule m_pq of Veeorg's exact metric ladder M is a super Δ-point and whether it is a super Daugavet point in the real Lipschitz-free space F(M).

Original ladder dyadic levels of height and mesh 2^-n with distinct-level distance min{x+x',2-x-x'}+|h-h'|, endpoints (0,0),(1,0), same-space weak topology, no extra points or renorming.

[Published p.34 immediately before Example 4.16, author preprint §4.3.1, and Veeorg thesis p.111 final sentence](https://doi.org/10.4064/dm230728-21-3)

## Result

The original real Lipschitz-free space, original endpoints, original weak topology. The distinguished molecule is a super $\Delta$-point. There is a nonempty relative weak open subset of the original unit ball on which every distance from it is less than $15/8$. Thus it is not a super Daugavet point. Both conclusions are invariant under negating the molecule.

## Proof and verification

Exact prescribed metric: Veeorg, [arXiv:2111.14393, Example 3.1](https://arxiv.org/html/2111.14393#S3), *Studia Math.* 268 (2023), [DOI](https://doi.org/10.4064/sm220207-30-4). The two questions are explicitly posed by Martín–Perreau–Rueda Zoca, *Dissertationes Math.* 594 (2024), [DOI](https://doi.org/10.4064/dm230728-21-3), printed p.34 directly before Example 4.16, also [preprint §4.3.1](https://arxiv.org/html/2301.04433#S4.SS3.SSS1) and [Veeorg thesis printed p.111](https://dspace.ut.ee/server/api/core/bitstreams/a5767c39-cc5a-4a49-9af9-61542cd9b95a/content#page=111).

Scope: The original real Lipschitz-free space, original endpoints, original weak topology. The distinguished molecule is a super \(\Delta\)-point. There is a nonempty relative weak open subset of the original unit ball on which every distance from it is less than \(15/8\). Thus it is not a super Daugavet point. Both conclusions are invariant under negating the molecule.

Write \(p=(0,0),q=(1,0)\), \(h_n=2^{-n}\), \(S_n=\{(j h_n,h_n):0\le j\le 2^n\}\), and \(M=\{p,q\}\cup\bigcup_{n\ge1}S_n\). Within a level the distance is \(|s-t|\) for the first coordinates \(s,t\). Between levels it is \(\min\{s+t,2-s-t\}\) plus the difference in heights. The base point is \(p\). Let \(\mu=\delta_q-\delta_p\). The real free norm uses the unit ball of \(\operatorname{Lip}_0(M)\) in duality and has \(\|\delta_v-\delta_u\|=d(u,v)\). Its closed unit ball is the norm-closed convex hull of the ordered molecules \(m_{v,u}=(\delta_v-\delta_u)/d(u,v)\); this also follows by separation because the supremum of a linear functional on the ordered molecules is its Lipschitz norm.

## A relative weak open set that witnesses failure of super Daugavet

Work on the fixed third row, where \(h=1/8\). Put \(a=(3/8,h)\), \(b=(5/8,h)\), \(o=(1/2,h)\), \(L=d(a,b)=1/4\), and \(y_0=m_{b,a}\). The identity
\[
\mu-y_0=(\delta_q-\delta_b)+(\delta_a-\delta_p)
          -(L^{-1}-1)(\delta_b-\delta_a)
\]
gives
\[
\|\mu-y_0\|\le d(q,b)+d(a,p)+1-L
              =2-2L+2h=7/4 .
\tag{1}
\]

Define \(f\) to vanish off \(S_3\). On \(S_3\), it is the restriction of the continuous, piecewise affine function of the first coordinate with value zero at the endpoints \(0\) and \(1\), slope \(1\) on \([3/8,5/8]\) and slope \(-1/3\) on the two remaining intervals. It is 1-Lipschitz within \(S_3\). Moreover \(|f(s,h)|\le \frac13\min(s,1-s)\) for its first coordinates \(s\), which bounds its slope absolutely by \(1/3\) on every cross-level pair. Indeed \(\min(s,1-s)\le \min(s+t,2-s-t)\) for \(0\le t\le1\). On the other levels \(f=0\).

There are exactly three ordered molecules on which \(f=1\): the two rightward elementary molecules \(e_1=m_{o,a}\), \(e_2=m_{b,o}\), and their midpoint \(y_0=\tfrac12(e_1+e_2)\). Every other ordered molecule has \(f\le5/6\). For pairs inside \(S_3\) in the increasing direction, any interval extending outside \([3/8,5/8]\) has outside length at least \(1/8\) and total length at most 1, so its average slope is at most \(1-(4/3)(1/8)=5/6\). In the decreasing direction all slopes of the reversed intervals are at most \(1/3\). All other pairs have the bound already proved.

Let \(K=[e_1,e_2]\). For any \(\nu\) in the unit ball with \(f(\nu)>1-\eta\), approximate \(\nu\) in norm by finite convex combinations of ordered molecules which retain this strict inequality. In each combination the weight outside \(K\) is less than \(6\eta\), by the gap just shown. Replace the outside molecules by \(y_0\). The norm cost is at most \(12\eta\). By compactness of \(K\) the limit satisfies \(\|\nu-k\|\le12\eta\) for some \(k\in K\).

Define a second Lipschitz test \(\phi\) by taking value \(1/8\) at \(o\), zero on the rest of \(M\). The closest other grid points are distance \(1/8\), and all points of other levels are at least \(1/2\) from \(o\), so \(\|\phi\|_{\rm Lip}\le1\). On \(e_1,e_2\) this functional has values \(1,-1\). Therefore for \(k=\lambda e_1+(1-\lambda)e_2\) one has \(\|k-y_0\|\le |2\lambda-1|=|\phi(k)|\). If \(f(\nu)>1-\eta\) and \(|\phi(\nu)|<\tau\), it follows that \(\|\nu-y_0\|<\tau+24\eta\). Take \(\eta=1/384\) and \(\tau=1/16\). The two strict constraints define a nonempty relative weak open set containing \(y_0\), with \(\|\nu-y_0\|<1/8\) throughout. Equation (1) bounds its distance from \(\mu\) by \(15/8\). For arbitrary positive \(\eta,\tau\) the same construction also proves that \(y_0\) is a point of weak-to-norm continuity in the unit ball.

## Super Δ by sparse sampling in an arbitrarily fine row

Let a relative weak neighborhood of \(\mu\) be given by \(m\) tests \(g_1,\ldots,g_m\in\operatorname{Lip}_0(M)\) and positive tolerance. On \(S_n\) put \(p_n=(0,h_n)\), \(q_n=(1,h_n)\), and use all rightward normalized ordered molecules of adjacent pairs, denoted \(u_{n,j}\). Their average with weights \(h_n\) is \(\mu_n=\delta_{q_n}-\delta_{p_n}\). Since \(\|\mu_n-\mu\|\le d(p,p_n)+d(q,q_n)=2h_n\), it passes each fixed weak test arbitrarily closely for sufficiently large \(n\).

Apply finite-dimensional Carathéodory to the \(m\)-dimensional vectors \((g_i(u_{n,j}))_{i=1}^m\). A convex combination \(v_n\) of at most \(m+1\) of the row molecules has the same \(m\) evaluations as \(\mu_n\). This uses actual convex weights, so \(\|v_n\|\le1\). For \(m=0\) take one row molecule. Let \(k\le m+1\) be the number of selected grid edges. Define \(F_n\) on row \(S_n\) as the restriction of a function on \([0,1]\) beginning at zero, with slope \(-1\) on those \(k\) edges and slope \(1\) on the other edges. Its final value is \(D=1-2kh_n\). For \(n\) large \(0\le D\le1\). On each other level, including \(p,q\), define \(F_n(t,h)=D t\). All row functions are 1-Lipschitz and have common endpoint values \(0,D\). For any two different levels, use the common left endpoints to bound their values' difference by \(s+t\) and the common right endpoints to bound it by \(2-s-t\). This establishes the full 1-Lipschitz bound on \(M\), and \(F_n(p)=0\). By construction
\[
 F_n(\mu-v_n)=D+1=2-2kh_n\ge2-2(m+1)h_n .
\]
The same \(v_n\) passes the prescribed tests and attains distance arbitrarily near 2 for large \(n\). This proves the super \(\Delta\) condition with its original neighborhood quantifier.

## Source comparison

Veeorg Example 3.1 proves ordinary Daugavet. Abrahamsen et al., [JLMS e12913, Theorem 2.1](https://arxiv.org/html/2303.00511#S2), prove the free space is isomorphic to real \(\ell_1\), and the original Example 4.16 gives ccs \(\Delta\). Aliaga et al., [arXiv:2510.21234v2, Remark 6.9](https://arxiv.org/html/2510.21234v2#S6), cite a still-unpublished announcement of Basset–Perreau–Procházka–Veeorg concerning super \(\Delta\) for every \(\Delta\)-molecule. [Dantas, 2025 KIAS slides 134–135](https://sheldondantas.com/wp-content/uploads/2025/07/2025-June-Seoul-KIAS.pdf#page=135) also announce a finitely supported general theorem. These announcements cover the conclusion in the second proof section if their announced statements hold; that clause is here proved explicitly and is not separately counted. The new failure of super Daugavet for the original ladder is the first proof section. The modified ladder of Aliaga et al. adds endpoint pairs and does not settle this conclusion. The published and author copies, arXiv/HAL, indexed GitHub/Lean and native commits, issues, PRs, and repository searches were checked. Unauthenticated native code search returned 401. No source found in those checks decides the exact super Daugavet clause.
