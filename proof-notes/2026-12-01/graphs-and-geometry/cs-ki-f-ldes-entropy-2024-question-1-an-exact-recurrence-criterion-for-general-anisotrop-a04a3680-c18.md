# Csáki–Földes Entropy 2024 Question 1: an exact recurrence criterion for general anisotropic walks

[Research question card](../../../problems/graphs-and-geometry/cs-ki-f-ldes-entropy-2024-question-1-an-exact-recurrence-criterion-for-general-anisotrop-a04a3680-c18.md)

## Csáki–Földes Entropy 2024 Question 1: an exact recurrence criterion for general anisotropic walks

Give a necessary and sufficient condition for recurrence of the specified 2D nearest-neighbor row-anisotropic random walk.

All posited vertical probabilities 0<p_j≤1/2; horizontal probability 1/2−p_j in each direction on row j; at least one p_j<1/2. No lower p_j bound, no regularity or symmetry in j, and rows with p_j=1/2 are admissible.

[Csáki–Földes, Entropy 26 (2024), 1082, §2 p.3 Question 1, walk defined in §1 Eq. (1).](https://www.mdpi.com/1099-4300/26/12/1082/pdf?version=1733931085#page=3)

## Sharp anisotropic recurrence criterion

If S=∑_{k≥0}(∑_{j=−k}^k 1/p_j)^{−1}<∞, is the anisotropic nearest-neighbour walk on Z² transient?

Deterministic p_j∈(0,1/2] with inf_j p_j<1/2 per original setting. From (x,j) take either vertical step with probability p_j each and either horizontal step with probability 1/2−p_j each. No prescribed regular growth of the row sums.

[Endre Csáki, Antónia Földes and Pál Révész, Some results and problems for anisotropic random walks on the plane, arXiv:1501.02966v1 §1.2 Conjecture 1.1, model (1.1), criterion (1.8).](https://arxiv.org/abs/1501.02966)

## Result

**Answer.** Set $S_n=\sum_{|j|\le n}1/p_j$. The walk is recurrent if and only if

$$
\sum_{n=1}^{\infty}\frac{1}{\sqrt{nS_n}}=\infty .
\tag{1}
$$

The same formula gives recurrence in the additional, excluded case $p_j=1/2$ for every $j$, when the walk reduces to the one-dimensional simple symmetric walk in its starting column.

Strict counterexample to the universal implication in [Csáki–Földes–Révész, arXiv:1501.02966v1, §1.2 Conjecture 1.1 and equation (1.8)](https://arxiv.org/html/1501.02966v1#S1.SS2). The environment is deterministic, symmetric in the row coordinate, and all four nearest-neighbor transition probabilities are strictly positive. The same construction distinguishes the exact recurrence threshold and the original series threshold in one explicit family.

## Proof and verification

### Exact recurrence test for row-anisotropic walks

**Original target.** [Csáki–Földes, Entropy 26 (2024), 1082, Section 2 p.3 Question 1](https://www.mdpi.com/1099-4300/26/12/1082/pdf?version=1733931085#page=3) asks for an iff criterion for the row-anisotropic walk in Section 1 Eq. (1). At height \(j\), a step has probability \(p_j\) to each vertical neighbor and \(1/2-p_j\) to each horizontal neighbor. The test below holds for every deterministic sequence \(0<p_j\le 1/2\) with some \(p_j<1/2\), allowing arbitrarily small \(p_j\), rows with no horizontal moves, and no symmetry between positive and negative heights.

**Answer.** Set \(S_n=\sum_{|j|\le n}1/p_j\). The walk is recurrent if and only if
\[
\sum_{n=1}^{\infty}\frac{1}{\sqrt{nS_n}}=\infty .
\tag{1}
\]
The same formula gives recurrence in the additional, excluded case \(p_j=1/2\) for every \(j\), when the walk reduces to the one-dimensional simple symmetric walk in its starting column.

## 1. Electrical network and exact Fourier reduction

Use the #1714 v4248 substitution \(a_j=1/(2p_j)-1\): every vertical edge has conductance \(1\) and every horizontal edge at height \(j\) has conductance \(a_j\). The sum at each vertex in row \(j\) is \(2+2a_j=1/p_j\), so normalizing the conductances gives the original transition probabilities. When some \(a_j>0\), the network is connected. Recurrence is equivalent to zero capacity at \((0,0)\). Here capacity is the infimum of the sum of conductance times squared voltage drop over unordered edges, for finite-support real voltage functions equal to one at \((0,0)\). This is the standard finite wired Dirichlet principle and escape-probability identity. To see the zero criterion, wire the exterior of each finite neighborhood to zero. The harmonic voltage in the interior is the hitting probability of the origin before hitting the wired exterior, and its energy is the current out of the origin, namely the total incident conductance times the probability of hitting the exterior before first returning to the origin. The wired escape events decrease to the event of no return, up to a null event of staying forever in a finite set, which has probability zero in this connected infinite graph.

Constrain support in the vertical strip \(|j|\le M\) and let \(\mathrm{cap}_M\) be the resulting infimum, with all horizontal coordinates still available. Set \(d\mu(t)=dt/(2\pi)\) on \([-\pi,\pi]\) and \(\lambda(t)=2(1-\cos t)\). For a sequence \(u=(u_j)\), define
\[
Q_t(u)=\sum_j|u_{j+1}-u_j|^2+\lambda(t)\sum_j a_j|u_j|^2,\qquad
c_M(t)=\min_{\substack{u_0=1\\u_j=0\;( |j|>M)}}Q_t(u).
\]
This finite-dimensional strictly convex minimization has a unique minimizer \(v_{t,M}\). The vertical Dirichlet term is positive definite on the strip. The minimizer is real, even in \(t\), and continuous in \(t\) by the finite-dimensional linear Euler equations. In particular \(c_M(t)\) is positive, continuous and bounded away from zero for fixed \(M\).

Horizontal Plancherel identifies the voltage's total energy with \(\int Q_t(\widehat f(t))\,d\mu(t)\), and \(f(0,0)=1\) requires \(\int\widehat f_0(t)\,d\mu(t)=1\). For each complex vector \(u\), homogeneity gives \(Q_t(u)\ge c_M(t)|u_0|^2\), also when \(u_0=0\). Weighted Cauchy–Schwarz therefore shows that \(\mathrm{cap}_M\ge I_M^{-1}\), where \(I_M=\int c_M(t)^{-1}\,d\mu(t)\). Conversely set
\[
\widehat f(t)=\frac{v_{t,M}}{I_M c_M(t)}.
\]
The integral of its zeroth coordinate is one, and its energy is \(I_M^{-1}\). Its inverse Fourier transform is real by evenness and is horizontally in \(\ell^2\). Finite horizontal truncation preserves \(f(0,0)\) and converges in energy: in this fixed strip with finitely many finite \(a_j\), all edge-difference terms define a bounded quadratic form on the direct sum of horizontal \(\ell^2\) spaces, including the two vertical edges to the complement. Thus \(\mathrm{cap}_M=I_M^{-1}\) under the required finite-support convention.

As \(M\to\infty\), \(c_M(t)\) decreases to \(c(t)\), the infimum of \(Q_t\) over all finitely supported \(u\) with \(u_0=1\). Every finite support in the original graph lies in some strip, and monotone convergence now gives
\[
\mathrm{cap}(0,0)=\left(\int_{-\pi}^{\pi}\frac{d\mu(t)}{c(t)}\right)^{-1},
\tag{2}
\]
with the reciprocal of infinity interpreted as zero. No boundedness in \(j\) of the original conductances is needed for this limit.

## 2. The length scale of the fiber capacity

Write \(A_n=\sum_{|j|\le n}a_j\). When some \(a_j>0\), \(A_n\) is positive eventually. For \(t\ne0\) in \([-\pi,\pi]\) let \(N=N(t)\) be the first integer \(n\ge1\) for which \(\lambda(t)nA_n\ge1\). This integer exists as \(nA_n\to\infty\), and it tends to infinity as \(t\to0\) because each \(A_n\) is finite.

If the vertical part of \(Q_t(u)\) is at least \(1/(4N)\), this already gives the lower bound. Otherwise, telescoping from \(u_0=1\) and Cauchy–Schwarz along at most \(N\) vertical edges imply \(|u_j-1|<1/2\) for \(|j|\le N\). The potential part is therefore at least \(\lambda(t)A_N/4\ge1/(4N)\). This proves \(c(t)\ge1/(4N(t))\) at all nonzero \(t\).

For \(N\ge2\), the tent \(u_j=(1-|j|/(N-1))_+\) has vertical energy \(2/(N-1)\); its potential energy is at most \(\lambda(t)A_{N-1}<1/(N-1)\) by minimality of \(N\). In particular \(c(t)\le6/N(t)\) for all small nonzero \(t\). On the remainder of the circle, \(N(t)\) is bounded since \(\lambda(t)\) is bounded away from zero. Thus the reciprocal-capacity integral in (2) diverges precisely when \(\int N(t)\,d\mu(t)=\infty\).

For each integer \(n\ge1\), the nonzero frequencies with \(N(t)>n\) are exactly those with \(\lambda(t)nA_n<1\). Since \(\lambda(t)=4\sin^2(t/2)\) is comparable to \(t^2\) on \([-\pi,\pi]\), the measure of this set is comparable to \(\min\{1,(nA_n)^{-1/2}\}\), with the convention \(0^{-1/2}=\infty\). The integer layer-cake identity \(\int N\,d\mu=\sum_{n\ge0}\mu\{N>n\}\) proves recurrence exactly when the series of \((nA_n)^{-1/2}\) diverges after discarding its finite initial segment of zero \(A_n\).

## 3. Comparison with the stated answer

Here \(S_n=2(A_n+2n+1)\). If \(\liminf_n A_n/n>0\), then \(S_n\) and \(A_n\) are comparable eventually and the two tests agree. If this liminf is zero, choose \(n_k\ge2\) increasing with \(n_{k+1}>2n_k\) and \(A_{n_k}\le n_k\). For \(n_k/2\le n\le n_k\), monotonicity gives \(A_n\le n_k\) and \(S_n\le 8n_k\). Each of the disjoint integer intervals from \(\lceil n_k/2\rceil\) to \(n_k\) contributes at least \(1/(2\sqrt{8})\) to (1). That series diverges, and so does the \(A_n\)-version since \(S_n\ge A_n\). This completes both implications.

For instance, in #1714 v4248's deterministic example with peaks at heights \(4^j\), \(S_n\asymp j^\alpha 4^j\) on \(4^j\le n<4^{j+1}\). Equation (1) gives a block contribution of order \(j^{-\alpha/2}\) and recovers recurrence exactly for \(\alpha\le2\). Its original cutset series instead has block contribution \(j^{-\alpha}\), so the whole interval \(1<\alpha\le2\) gives legal violations of the older converse. The actual reuse is the conductance representation and the original reversible walk's capacity identity. Fourier diagonalization replaces that earlier author's example-specific cutoff and flow constructions.

## Scope of published precedents checked

- [Csáki–Földes, Entropy 26 (2024), 1082, §2 pp.2–3 Equations (6)–(8)](https://www.mdpi.com/1099-4300/26/12/1082/pdf?version=1733931085#page=3) supplies recurrence if \(\sum 1/S_n=\infty\), and transience under a positive-power asymptotic with power-saving remainder. Since \(S_n\ge 4n+2\), that known recurrence criterion implies (1)'s divergence; the sparse peaks above show the converse fails. Formula (1) also pays the stated positive-power transience regime directly.
- [Brémont, ALEA 14 (2017), 751–798, Hypothesis 1.1(1), Proposition 2.5(2)](https://alea.math.cnrs.fr/articles/v14/14-36.pdf) has a general zero-horizontal-drift layered test under positive uniform lower bounds on vertical and horizontal move probabilities and uniform moment assumptions. With equal vertical probabilities this hypothesis excludes the original target's arbitrarily small \(p_j\) and its \(p_j=1/2\) rows, and the covered uniformly positive vertical case is already recurrent by the question's Corollary 1. General layered criteria and classical capacity methods are inherited context. This proof uses a normalization under which vertical edge conductance remains exactly one even as the vertical move probability goes to zero, so the full unbounded-row contract is handled in the strip limit.
- Indexed journal and preprint searches by exact title, author bibliography, nearby layered criteria, arXiv, Clawrxiv, Hexagon, MathDB and GitHub/Lean gave no complete same-contract statement at the author's check. Same-version independent qualification remains to be decided. Treat #1714 and #27087 as one contribution family in round statistics.

### A recurrent anisotropic walk with a finite Csáki–Földes–Révész series

**Scope.** Strict counterexample to the universal implication in [Csáki–Földes–Révész, arXiv:1501.02966v1, §1.2 Conjecture 1.1 and equation (1.8)](https://arxiv.org/html/1501.02966v1#S1.SS2). The environment is deterministic, symmetric in the row coordinate, and all four nearest-neighbor transition probabilities are strictly positive. The same construction distinguishes the exact recurrence threshold and the original series threshold in one explicit family.

## Original contract and strongest direct prior

At a point \((x,y)\), the probability is \(p_y\) for each vertical neighbor and \(1/2-p_y\) for each horizontal neighbor, with \(0<p_y\le1/2\) and some \(p_y<1/2\). The authors conjectured that \(\sum_{k\ge0}(\sum_{y=-k}^k1/p_y)^{-1}<\infty\) forces transience. Original Theorem 1.1 pays the opposite divergence direction via square cutsets. Its Theorem 1.2 pays transience under a positive-power growth law with power-saving error, which the environment below does not satisfy. Csáki–Földes [Entropy 26 (2024), 1082, §2 Equations (6)–(8) and Question 1](https://www.mdpi.com/1099-4300/26/12/1082) explicitly restates the unproved convergence implication and poses the broader criterion. Their follow-up [In memoriam Pál Révész, §4, DOI 10.1007/s10998-024-00580-7](https://doi.org/10.1007/s10998-024-00580-7) records the same issue. Their [K-comb paper, §1](https://www.math.csi.cuny.edu/~foldes/pdf/96.pdf) imposes only finitely many unit horizontal rows and does not supply the large-conductance family. Journal/author bibliography, arXiv, Clawrxiv, Hexagon, MathDB, GitHub and Lean contract searches gave no exact same-scope witness. Standard network tools below are inherited, and the row design and test functions are explicit here.

## Construction and the finite series

Write \(h_j=4^j\) for \(j\ge1\). For a parameter \(\alpha\ge0\), set the horizontal row conductance
\[
a_y=\begin{cases} j^\alpha h_{j+1}, & y=\pm h_j,\ j\ge1,\\
1,&\text{otherwise},\end{cases}
\qquad p_y=\frac1{2(1+a_y)}.
\]
Every vertical edge has conductance \(1\) and every horizontal edge at level \(y\) has conductance \(a_y\). The total incident conductance is \(2(1+a_y)\), so this network gives precisely the original discrete-time chain at every vertex. Its conductances are finite and strictly positive.

For \(h_j\le k<h_{j+1}\), the two spike rows give \(\sum_{|y|\le k}1/p_y\ge4j^\alpha h_{j+1}\). The sum also has an upper bound of a constant times \(j^\alpha h_j\): the unspiked rows contribute at most \(4(2h_{j+1}+1)\), and the spike contribution above that baseline is no larger than \(4\sum_{i=1}^{j}i^\alpha h_{i+1}\le (64/3)j^\alpha h_j\). Thus the contribution of this whole block is bounded above and below by fixed positive multiples of \(j^{-\alpha}\), since the block length is \(3h_j\). The finitely many smaller \(k\) have finite terms. Consequently the original series converges exactly for \(\alpha>1\).

## Recurrence for \(\alpha\le2\)

Let \(W_j=\lceil j^{\alpha/2}h_j\rceil\). Define \(\eta(u)=1\) for \(0\le u\le1\), \(\eta(u)=2-u\) for \(1\le u\le2\), and \(\eta(u)=0\) for \(u\ge2\). Define the product cutoff
\[
f_j(x,y)=\eta(|x|/W_j)\eta(|y|/h_j).
\]
It is equal to one on the inner rectangle \([-W_j,W_j]\times[-h_j,h_j]\). Its gradient is supported on edges whose endpoints both lie in the outer rectangle \([-2W_j,2W_j]\times[-2h_j,2h_j]\). Indeed, the coordinates are integers and the outer endpoints are already zero, so an edge crossing outside the outer rectangle contributes zero. Since \(2h_j\le h_{j+1}\) and \(2W_j\le W_{j+1}\), the outer rectangle of each cutoff is contained in the inner rectangle of every later cutoff. Their nonzero edge-gradient supports are pairwise disjoint.

Use \(\mathcal{E}(f)=\sum_{\{v,w\}}c(v,w)(f(v)-f(w))^2\) over unordered edges. The horizontal increment is at most \(1/W_j\), and for each active row there are at most \(4W_j\) active edges. As \(2h_j<h_{j+1}\),
\[
\sum_{|y|\le 2h_j}a_y\le4h_j+1+2\sum_{i=1}^j i^\alpha h_{i+1}\le 16 j^\alpha h_j .
\]
The vertical increment is at most \(1/h_j\), with at most \(4h_j\) active edges per column and at most \(4W_j+1\) active columns. Thus
\[
\mathcal E(f_j)
\le\frac{4}{W_j}\sum_{|y|\le2h_j}a_y
+\frac{4(4W_j+1)}{h_j}
\le 104 j^{\alpha/2}.
\]
For the last step use \(j^{\alpha/2}h_j\le W_j\le 2j^{\alpha/2}h_j\) and \(h_j\ge1\). Set \(Z_N=\sum_{j=1}^N j^{-\alpha/2}\) and \(F_N=Z_N^{-1}\sum_{j=1}^N j^{-\alpha/2}f_j\). This has finite support and \(F_N(0,0)=1\); by disjoint gradients \(\mathcal E(F_N)\le104/Z_N\to0\) for \(\alpha\le2\).

Here the recurrence inference is the electrical Dirichlet principle [Lyons–Peres, Probability on Trees and Networks, §2.4 Dirichlet principle, §2.5 Theorem 2.11](https://rdlyons.pages.iu.edu/prbtree/). For completeness, wire the complement of a finite set containing the support to one sink. The finite equilibrium potential with values 1 at the origin and 0 at the sink minimizes energy (discrete summation by parts cancels the cross term against any competing potential). Its energy is the equilibrium current out of the origin, equal to the incident conductance at the origin times the probability that the walk exits the set before its first positive return. Exhausting the graph gives the nonreturn probability, which is zero by the displayed upper bounds. Positivity and connectivity then give recurrence.

Taking \(\alpha=2\) refutes Conjecture 1.1. In particular \(\sum_{h_j\le k<h_{j+1}}(\sum_{|y|\le k}1/p_y)^{-1}\le (4j^2)^{-1}\), while the resistance lower bound from the annular cutoffs grows at least harmonically. This is the same actual conductance budget in both estimates.

## Matching transience in the constructed family

For \(\alpha>2\), use a unit flow to infinity. Send one unit from the origin straight up to height \(h_1\) at \(x=0\). On row \(h_j\), redistribute the entering mass, uniform on columns \([-W_{j-1},W_{j-1}]\) for \(j\ge2\) and a point mass for \(j=1\), to the uniform probability on \([-W_j,W_j]\). On a horizontal edge \(x\to x+1\), send the cumulative excess of incoming over outgoing mass on columns at most \(x\); its absolute value is at most one and its divergence is the indicated difference. Only the \(2W_j\) internal horizontal edges of the interval can carry it. Send the new mass upwards on its columns to row \(h_{j+1}\). The redistribution has energy at most \(2W_j/(j^\alpha h_{j+1})\) and the upward rectangle has energy \((h_{j+1}-h_j)/(2W_j+1)\). Both cost at most a fixed multiple of \(j^{-\alpha/2}\), and different layers have disjoint edges. The source path has finite energy, and the infinite assignment has unit divergence at the origin and zero elsewhere. Therefore the flow has finite energy for \(\alpha>2\) and the walk is transient by the same electrical theorem. The family has exact transition at \(\alpha=2\), whereas the original series transitions at \(\alpha=1\).
