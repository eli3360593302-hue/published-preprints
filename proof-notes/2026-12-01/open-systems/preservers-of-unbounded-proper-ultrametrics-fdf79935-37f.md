# Preservers of unbounded proper ultrametrics

[Research question card](../../../problems/open-systems/preservers-of-unbounded-proper-ultrametrics-fdf79935-37f.md)

## Original problem

Let A be the class of all unbounded ultrametric spaces (X,d) such that every bounded closed subset of X is compact. For a class C of semimetric spaces, write P_C for the set of all functions f:[0,∞)→[0,∞) such that (X,f∘d) belongs to C for every (X,d) in C, where (f∘d)(x,y)=f(d(x,y)); let CU be the class of compact ultrametric spaces. Prove or disprove that P_A consists exactly of those f in P_CU satisfying lim_{t→+∞}f(t)=+∞.

[Section 5](https://arxiv.org/abs/2401.15922)

## Result

**Proof.** For necessity, fix any nonempty compact ultrametric core $(K,d)$. Choose $0<r_1<r_2<\cdots$ with $r_1>\operatorname{diam}K$ and $r_n\to\infty$. Extend $K$ by new points $q_n$ at distance $r_n$ from every core point, with $d(q_i,q_j)=\max(r_i,r_j)$ for different tail indices. This is an ultrametric by direct inspection of triples. Every bounded subset is contained in $K$ and finitely many tail points, a compact union. The extended space is proper and unbounded. Applying a presumed $f\in P_{\mathcal A}$ shows that every compact core has an ultrametric after composition, as a subspace of the transformed extension. Taking one-, two- and three-point cores gives $f(0)=0$, $f(t)>0$ for $t>0$, and $f(s)\le f(t)$ for $0<s<t$ from the triple with distances $(s,t,t)$. Hence $f$ is nondecreasing. In the transformed extension the core is bounded by $f(\operatorname{diam}K)$ and is closed because each tail point is separated from it by at least $f(r_1)>0$. Properness of the transformed extension implies that the core is compact for its transformed ultrametric. As the core was arbitrary, $f\in P_{\mathrm{CU}}$.

## Proof and verification

Original question: Dovgoshey, [Strongly ultrametric preserving functions, arXiv:2401.15922v2](https://arxiv.org/html/2401.15922v2#S5), Conjecture 38 and Eq. (70), also published as [Topology and its Applications 351, 108931](https://doi.org/10.1016/j.topol.2024.108931). For the class $\mathcal A$ of unbounded ultrametric spaces in which every closed bounded subset is compact, the proposed identity is
$$
 P_{\mathcal A}=\{f\in P_{\mathrm{CU}}:\lim_{t\to\infty}f(t)=+\infty\},
$$
where $P_{\mathrm{CU}}$ is the class of functions preserving compact ultrametric spaces by composition with their metric.

**Scope.** All functions $f:[0,\infty)\to[0,\infty)$ from the original question, with no continuity, monotonicity or measurability assumed at the outset. All unbounded proper ultrametric spaces, including ones with accumulation points.

**Proof.** For necessity, fix any nonempty compact ultrametric core $(K,d)$. Choose $0<r_1<r_2<\cdots$ with $r_1>\operatorname{diam}K$ and $r_n\to\infty$. Extend $K$ by new points $q_n$ at distance $r_n$ from every core point, with $d(q_i,q_j)=\max(r_i,r_j)$ for different tail indices. This is an ultrametric by direct inspection of triples. Every bounded subset is contained in $K$ and finitely many tail points, a compact union. The extended space is proper and unbounded. Applying a presumed $f\in P_{\mathcal A}$ shows that every compact core has an ultrametric after composition, as a subspace of the transformed extension. Taking one-, two- and three-point cores gives $f(0)=0$, $f(t)>0$ for $t>0$, and $f(s)\le f(t)$ for $0<s<t$ from the triple with distances $(s,t,t)$. Hence $f$ is nondecreasing. In the transformed extension the core is bounded by $f(\operatorname{diam}K)$ and is closed because each tail point is separated from it by at least $f(r_1)>0$. Properness of the transformed extension implies that the core is compact for its transformed ultrametric. As the core was arbitrary, $f\in P_{\mathrm{CU}}$.

If $f$ fails to tend to $+\infty$, there is a strictly increasing sequence $r_n\to\infty$ and a finite $M$ with $f(r_n)\le M$ for every $n$. Use the same extension with a singleton core and this tail. It is unbounded and proper, but all distances of its transformed space are at most $M$, contradicting $f\in P_{\mathcal A}$. The tail alone tests divergence, with no reliance on an assumed growth profile.

For sufficiency let $f\in P_{\mathrm{CU}}$ and $f(t)\to\infty$. The source's Theorem 29 identifies $P_{\mathrm{CU}}$ with the strongly ultrametric preserving functions, so $f\circ d$ is an ultrametric with the same topology as $d$ for every ultrametric $d$. Take any $(X,d)\in\mathcal A$. The divergence of $f$ sends unbounded distances in $X$ to unbounded distances in the transformed space. If $S$ is a nonempty closed bounded set for $f\circ d$, it is $d$-closed by the topology identity. Fix $s\in S$. The numbers $f(d(s,x))$ for $x\in S$ have a common finite upper bound, so by divergence their input distances are also bounded. Thus $S$ is $d$-bounded and $d$-compact, and the same topology makes it compact for $f\circ d$. The empty set is immediate. This proves properness and both directions of the proposed identity.

**Earlier scope.** The source already supplies the compact-preserver theorem used in the sufficiency direction and states this unbounded proper class separately as an open conjecture. The attachment tests give the necessary compact-core and divergent-tail implications with the original arbitrary-function quantifier. A source-identifier, author-follow-up and exact conjecture target search on 1 December 2026 located no subsequent covering proof. The neighboring locally finite uniformly discrete class of Conjecture 39 is a separate question, with no need for continuity at zero in its criterion.
