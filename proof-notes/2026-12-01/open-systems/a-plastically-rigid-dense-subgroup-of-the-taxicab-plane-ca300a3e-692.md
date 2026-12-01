# A plastically rigid dense subgroup of the taxicab plane

[Research question card](../../../problems/open-systems/a-plastically-rigid-dense-subgroup-of-the-taxicab-plane-ca300a3e-692.md)

## Original problem

Theorem 3 guarantees a dense plastic subgroup of (R²,||(x,y)||₂=sqrt(x²+y²)); does there exist an additive subgroup H of R² that is dense in (R²,||(x,y)||₁=|x|+|y|) and is plastic for the restricted ℓ₁ metric, meaning that every bijection f:H→H satisfying ||f(u)-f(v)||₁≤||u-v||₁ for all u,v∈H also satisfies ||f(u)-f(v)||₁=||u-v||₁ for all u,v∈H?

[Section 8](https://arxiv.org/abs/2510.10537)

## Result

Now take a nonexpansive bijection $f:H\to H$. It extends by density and completeness to a nonexpansive $F:E\to E$, which occurs at stage $\alpha$. The diagonalization cannot have added the witness $x,F(x)$, so $|D_\alpha|<\mathfrak c$. Fix the corresponding $A$ at that stage. Every closed fiber of $F$ is countable, since otherwise it contains a Cantor set and hence two disjoint Cantor sets. Both would meet $H$, contrary to injectivity on $H$. Thus $F^{-1}(A)$ has cardinal $<\mathfrak c$. For a fixed $a\in A$ and integer $|n|\ge2$, the equation $F(x)=a+nx$ has at most one solution by nonexpansion. Consequently

$$
B=\{x: F(x)\notin (A+x)\cup(A-x)\}
 \quad\text{satisfies}\quad |B|<\mathfrak c.
$$

Only a finite sum of cardinal bounds $\max(\aleph_0,|A|,|D_\alpha|)<\mathfrak c$ is used.

## Proof and verification

**Scope.** 原 Banakh–Mazurenko–Zavarzina §8 Problem 6，ZFC 下整个实 \(\ell_1^2\)。事实上，任意有限维实赋范空间都有这样的稠密加法子群，且每个非扩张自双射都是平移后乘 \(\pm1\)。

Source: [arXiv:2510.10537v2, §8 Problem 6](https://arxiv.org/html/2510.10537v2#S8), [published record](https://www.sciencedirect.com/science/article/abs/pii/S0166864126000921), Topology Appl. 384, 109802. The transfinite construction below is the source §7 construction simplified to the complete finite-dimensional ambient space. The new return is to use just the line directions in which the norm has unique weighted midpoints, and derive the global map without needing strict convexity in other directions. The source specifically sets this remaining case as Problem 6.

## 1. Construction and what an extension can look like

Let \(E\ne0\) be a finite-dimensional real normed space and let \(\mathfrak c=|\mathbb R|\). Enumerate all nonexpansive selfmaps of \(E\) and all Cantor subsets of \(E\) as \((F_\alpha,C_\alpha)_{\alpha<\mathfrak c}\), allowing repetitions. There are at most \(\mathfrak c\) of each, by separability and determination by a countable dense set or a countable base. Start with a countable dense additive subgroup. Recursively enlarge the subgroup and a disjoint set of forbidden points; before stage \(\alpha\), each has cardinal at most \(\max(\aleph_0,|\alpha|)\). At stages with two steps below the same bound holds, and at limit stages take the corresponding unions.

Given current subgroup \(A\) and disjoint forbidden set \(V\), a candidate \(x\) may be adjoined without intersecting \(V\) unless \(x=(v-a)/n\) for some \(v\in V\), \(a\in A\), \(n\in\mathbb Z\setminus\{0\}\). The excluded set has cardinal \(<\mathfrak c\). First adjoin a point of \(C_\alpha\) outside it. Denote the updated subgroup again by \(A\). Let
\[
D_\alpha=\{x:F_\alpha(x)\notin A+\mathbb Z x\}.
\]
If this set has size \(\mathfrak c\), adjoin a point \(x\in D_\alpha\) outside the same obstruction set, and add \(F_\alpha(x)\) to \(V\). The defining inequality ensures disjointness after both operations. Otherwise do nothing. Unions give a dense subgroup \(H\) meeting every Cantor subset, and forbidden points never enter \(H\). The cardinal statements require no regularity assumption on \(\mathfrak c\): at each ordinal below the initial ordinal \(\mathfrak c\) only a bounded finite number of generators/forbidden points per stage was added.

Now take a nonexpansive bijection \(f:H\to H\). It extends by density and completeness to a nonexpansive \(F:E\to E\), which occurs at stage \(\alpha\). The diagonalization cannot have added the witness \(x,F(x)\), so \(|D_\alpha|<\mathfrak c\). Fix the corresponding \(A\) at that stage. Every closed fiber of \(F\) is countable, since otherwise it contains a Cantor set and hence two disjoint Cantor sets. Both would meet \(H\), contrary to injectivity on \(H\). Thus \(F^{-1}(A)\) has cardinal \(<\mathfrak c\). For a fixed \(a\in A\) and integer \(|n|\ge2\), the equation \(F(x)=a+nx\) has at most one solution by nonexpansion. Consequently
\[
 B=\{x: F(x)\notin (A+x)\cup(A-x)\}
 \quad\text{satisfies}\quad |B|<\mathfrak c.
\]
Only a finite sum of cardinal bounds \(\max(\aleph_0,|A|,|D_\alpha|)<\mathfrak c\) is used.

## 2. Lines parallel to extreme points

Fix a line \(L\) parallel to an extreme point \(e\) of the unit ball. For each \(a\in A\) and sign \(s\), the closed set
\[
 I_{a,s}=\{x\in L:F(x)=a+sx\}
\]
is an interval, possibly empty, singleton or unbounded. To see this, for endpoints \(x,y\) in that set and \(z=(1-\theta)x+\theta y\) strictly between them, the Lipschitz and triangle inequalities force equality in both endpoint bounds on \(F(z)\). The unit direction of \(F(y)-F(x)\) is \(e\) or \(-e\); the two normalized summands in the triangle equality are unit vectors whose convex combination is that extreme point. They both equal it, so \(F(z)=a+sz\).

Distinct interval interiors are disjoint. Same-sign coincidence would require equal \(a\), and opposite signs meet at most at one point. Let \(K\) be the relatively closed complement in \(L\) of the union of the interiors. Every point of \(K\) belongs to \(B\) or is a boundary point of one of these \(2|A|\) intervals, with at most two per interval. Thus \(K\) has size less than \(\mathfrak c\). Since any uncountable closed subset of a line has a Cantor subset, \(K\) is countable.

If \(K\) were nonempty, the Baire theorem on the closed line subset \(K\) would give an isolated point \(p\) of \(K\). The two open sides of a small interval about \(p\) each lie in one interval interior, by connectedness and disjointness of these open interiors. Continuity gives the corresponding affine laws also at \(p\). They must have opposite signs, since same signs give the same translation by evaluation at \(p\), making \(p\) interior as well. Thus \(2p\) is a signed difference of their two translations in \(A\), and belongs to \(H\). Choose \(x\in H\) on one of the open sides (it contains a Cantor set). Its reflection \(2p-x\) is in \(H\) and the other open side, and the two opposite affine laws and equality at \(p\) imply \(F(x)=F(2p-x)\). This contradicts injectivity. Therefore \(K=\varnothing\), and connectedness of \(L\) gives one law \(F(x)=a+sx\) on the entire line.

## 3. Return to the ambient space

The finite-dimensional ball is the convex hull of its extreme points and has nonempty interior, so take a basis \(e_1,\ldots,e_d\) of extreme points. In this basis, changing one input coordinate \(x_i\) affects only output coordinate \(i\), by the preceding conclusion for its parallel lines. Varying all other coordinates one at a time shows \(F_i(x)=g_i(x_i)\). On the line \(\mathbb R e_i\), the affine law gives \(g_i(t)=b_i+s_i t\) for a constant sign \(s_i\). Thus \(F(x)=b+\sum_i s_i x_i e_i\). Should both signs occur, on the diagonal line \(x=t\sum_i e_i\), each equation \(F(x)=a+s x\), for one pair \(a\in A,s\in\{\pm1\}\), has at most one solution \(t\), by a coordinate \(s_i\ne s\). Since the collection of pairs has size less than \(\mathfrak c\), continuum many points of this line would lie in \(B\), a contradiction. Hence \(F=b+s\operatorname{id}\); its restriction is an isometry, and \(b=f(0)\in H\).

In the requested plane, it suffices to take the two coordinate directions, which are extreme for \(\ell_1^2\). This answers Problem 6 with the original norm throughout. Neither strict convexity of the plane nor a change of metric is needed.

## Prior comparison

The source's Theorem 2 concerns a dense subspace without subgroup closure. Its Theorem 3 concerns strictly convex norms and supplies the transfinite exclusion mechanism reused here. The original §7 continuation through all metric lines is replaced by continuation along a basis of extreme directions and a diagonal cardinality argument. Work on plastic unit balls in the references does not assert the existence of dense additive subgroups of the whole plane. Current searches of the exact phrase, source identifier, exact-subgroup terms, polyhedral finite-dimensional variants, and GitHub/Lean did not locate an earlier solution. The journal landing page was checked, and the exact question and cited construction were read in the latest author version.
