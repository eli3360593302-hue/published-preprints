# Closed reachable range for finitely many point sources at short times

[Research question card](../../../problems/open-systems/closed-reachable-range-for-finitely-many-point-sources-at-short-times-27d5fc61-f29.md)

## Original problem

Classify energy-norm closedness of the reachable set for arbitrary finitely many distinct point sources in the genuine short-time range 0<T<2d/c. Source gives supported equation at all times, gives full closure classification for two and three sources, and for any number of sources only in the long-time Fourier range.

Original fixed Dirac source positions on the line, c>0 and original L² time controls; the reachable set from zero in the full physical energy space, exact finite control time. Inner arcs and translation angles as in the original Theorem 1.1. Arbitrary real positions and finite number of sources.

[arXiv:2611.33568v1 §1.1 explicit classification of closedness, §1.3 (1.5)–(1.6) and summary lines (i)–(iii), Theorem 1.1, Lemma 4.3 (long-time lift)](https://arxiv.org/pdf/2611.33568v1#page=2)

## Result

For every finite set of at least two distinct point sources in Ammari–Sini's whole-line wave equation, and every $T>0$, the reachable range is closed in the original energy space exactly when the connected components of an explicit graph on their defect circle have essentially uniformly bounded size. The source already proves closedness for a single source. This answers the closedness classification requested in §1.1 for arbitrary finite source placements, including the short-time cases with at least four sources left at the supported rotation equation in Theorem 1.1. A symmetric four-source placement already has dense nonclosed range at half the previously highlighted long-time threshold. [Original problem and energy topology](https://arxiv.org/pdf/2611.33568v1#page=2), [supported rotation equation](https://arxiv.org/pdf/2611.33568v1#page=3).

## Proof and verification

**Scope.** For every finite set of at least two distinct point sources in Ammari–Sini's whole-line wave equation, and every \(T>0\), the reachable range is closed in the original energy space exactly when the connected components of an explicit graph on their defect circle have essentially uniformly bounded size. The source already proves closedness for a single source. This answers the closedness classification requested in §1.1 for arbitrary finite source placements, including the short-time cases with at least four sources left at the supported rotation equation in Theorem 1.1. A symmetric four-source placement already has dense nonclosed range at half the previously highlighted long-time threshold. [Original problem and energy topology](https://arxiv.org/pdf/2611.33568v1#page=2), [supported rotation equation](https://arxiv.org/pdf/2611.33568v1#page=3).

## 1. The geometric test and the physical defect lift

Let \(M\ge2\), set \(d=z_M-z_1\), \(d_j=z_j-z_1\), and use the circle \(X=\mathbb R/(2d\mathbb Z)\). For each inner source \(j=2,\ldots,M-1\), put
$$
\alpha_j=2d_j,\qquad A_j=[-d_j,cT-d_j]\pmod{2d}
$$
as in the source; \(A_j=X\) if \(cT\ge2d\). Join \(x\) to \(x+\alpha_j\) by an undirected edge with label \(j\) whenever \(x\in A_j\), and let \(C(x)\) be its component. A pair of vertices can have more than one labelled edge. Membership of arc endpoints makes no difference, since one may remove their countable translates under the rotations.

The criterion is
$$
\mathcal R(T)\text{ closed in }\mathcal X
\quad\Longleftrightarrow\quad
\exists N<\infty:\ |C(x)|\le N\quad\text{for a.e. }x\in X.
\tag{1}
$$
This is a test on the prescribed source positions and time, with no unknown state or control. For a given proposed \(N\) it is a finite test: enumerate signed labelled walks of length at most \(N\) and count their distinct endpoints reachable from \(x\). Realizability of each walk is determined by a finite intersection of translated arcs. The count is therefore constant on the pieces cut out by finitely many endpoints. If the graph ball of radius \(N\) has at most \(N\) vertices, the component has at most \(N\): a vertex at distance \(N\) would give at least \(N+1\) distinct vertices, and otherwise the ball already exhausts the component.

First we pay the physical reduction at short times. The source's energy and support coordinates are \(R,L\) from (1.3) and \((S_T)\), with \(\|U\|_{\mathcal X}^2=2(\|R\|_2^2+\|L\|_2^2)/k\) and the additional compatibility \(\int R=\int L\). For \(g\in L^2_0(X)\) choose its representative on \([-d,d)\). Take
$$
R(z_1+y)={\bf1}_{[0,d)}(y)g(y),
\qquad
L(z_1-y)=-{\bf1}_{[-d,0)}(y)g(y).
\tag{2}
$$
Both resulting physical invariants are supported in the outer spatial interval, so they satisfy the source's \((S_T)\) for every \(T>0\). Their integrals agree because \(g\) has mean zero. The reconstructed energy state \(Jg\) belongs to \(\mathcal A_T\), with a compact displacement representative, and satisfies \(G_TJg=g\) and \(\|Jg\|_{\mathcal X}^2=2\|g\|_2^2/k\). This gives a bounded right inverse at every short time, by using both directions of the outgoing field. The source's Lemma 4.3 used a one-direction lift at long time. [Original defect quotient and lift](https://arxiv.org/pdf/2611.33568v1#page=8).

Let \(D:\bigoplus_j L^2(A_j)\to L^2_0(X)\) be the bounded operator
$$
Df(y)=\sum_j\big(f_j(y-\alpha_j)-f_j(y)\big),
\tag{3}
$$
with zero extension of the \(f_j\). The original Theorem 1.1 states \(\mathcal R(T)=G_T^{-1}(\operatorname{ran}D)\) inside the closed physical space \(\mathcal A_T\). If \(\operatorname{ran}D\) is closed, continuity gives physical closedness. Conversely if \(g_m\in\operatorname{ran}D\) tends to \(g\), then \(Jg_m\to Jg\); physical closedness implies \(g=G_TJg\in\operatorname{ran}D\). Thus (1) is exactly a closed-range problem for (3).

## 2. Bounded components give a uniform Poincaré inequality

Work temporarily with \(D\) taking values in all \(L^2(X)\); closedness is the same. Its adjoint and its kernel are
$$
D^*u=\big({\bf1}_{A_j}(x)[u(x+\alpha_j)-u(x)]\big)_j,\qquad
\mathcal K=\ker D^* .
\tag{4}
$$
After discarding a rotation-invariant null set depending on \(u\), every \(u\in\mathcal K\) is constant along all paths in the graph. The Hilbert closed-range criterion is \(\|u\|_2\le C\|D^*u\|\) on \(\mathcal K^\perp\).

Suppose \(|C(x)|\le N\) a.e. and set \(m_u(x)=|C(x)|^{-1}\sum_{y\in C(x)}u(y)\). This is a measurable \(L^2\) function in \(\mathcal K\). To justify the averaging in Lebesgue measure, the distinct translations generated by the \(\alpha_j\)'s form a countable group, and whether \(y=x+g\) belongs to \(C(x)\) is measurable as a countable union over finite walks. For integrable nonnegative \(H\), a change of variables for each group translation gives
$$
\int_X\sum_{y\in C(x)} H(x,y)\,dx
=\int_X\sum_{x\in C(y)}H(x,y)\,dy .
\tag{5}
$$
The formula follows by monotone summation and symmetry of component membership. Applying it to the Jensen bound for \(|m_u|^2\) gives \(\|m_u\|_2\le\|u\|_2\).

Within a component every point can be reached from \(x\) by a path of length at most \(N-1\). Cauchy–Schwarz along a path and Jensen for the average give
$$
|u(x)-m_u(x)|^2
\le N\sum_{v\in C(x)}\sum_{j:\,v\in A_j}|u(v+\alpha_j)-u(v)|^2.
$$
Integrating and applying (5) bounds the right-hand side by \(N^2\|D^*u\|^2\). For \(u\perp\mathcal K\), the left norm is at least \(\|u\|_2^2\). This proves sufficiency in (1). In this case the exact defect range is the annihilator of the functions constant on each component, equivalently the defects whose sum on each component is zero a.e. Closed-range duality also gives a solution of (3) of norm at most \(N\|G_TU\|_2\) for reachable \(U\). The source's bounded inner lift and outer correction then give a physical control of norm at most \(C_T(1+N)\|U\|_{\mathcal X}\), where \(C_T\) may depend on the fixed source positions and wave constants.

## 3. Components of unbounded size destroy the gap in \(L^2(X)\)

Let \(p=M-2>0\). The graph ball of radius \(r\) at any vertex has at most \((2r+1)^p\) vertices, since any walk of length \(r\) reaches the original point plus a combination of the commuting shifts with each integer coefficient between \(-r\) and \(r\). This volume bound holds also when the shifts satisfy rational relations.

Assume there is no essential uniform bound on component size. For every large integer \(R\) choose a vertex \(x\) away from every group translate of any arc endpoint, whose component has cardinality greater than \((10R+1)^p\). Such a choice is possible on a set of positive measure by hypothesis after removing the countable exceptional set. There is a vertex \(y\) in the same component with graph distance \(>5R\). For either center \(v=x,y\), among dyadic radii \(r\in[\sqrt R,R]\) one can choose one with
$$
|B(v,2r)|\le C_p |B(v,r)|.
\tag{6}
$$
Otherwise the product of the volume doubling ratios would exceed the polynomial bound for \(B(v,2R)\). For example, any constant \(C_p>2^{4p+4}\) works for all sufficiently large \(R\).

For each of the two chosen radii put
$$
\phi_v(z)=\max\{0,1-\operatorname{dist}(z,v)/(2r)\}
$$
on the component, and let \(E\) be the sum of squared labelled differences over graph edges. Every edge with a nonzero difference has both endpoints in the ball of radius \(2r\), and the difference is at most \(1/(2r)\). The degree with multiplicity is at most \(2p\). Since \(\phi_v\ge1/2\) on \(B(v,r)\), (6) gives \(E(\phi_v)/\sum|\phi_v|^2\le C'_p/R\). The two supports are disjoint with no edge between them. Dividing each \(\phi_v\) by its positive vertex sum and taking the difference gives a finite function \(\psi\) on the same component with
$$
\sum_z\psi(z)=0,\qquad 0<\sum_z|\psi(z)|^2,\qquad
\frac{E(\psi)}{\sum_z|\psi(z)|^2}\le C'_p/R.
\tag{7}
$$

These finite tests yield genuine functions in the circle Hilbert space. Form a finite list containing the support of \(\psi\), the translates of those vertices by all shifts \(\pm\alpha_j\), and vertices on fixed paths joining \(x\) to every support vertex. Choose an open interval \(I\) around \(x\) so small that the intervals \(I+z-x\) for the distinct listed vertices are pairwise disjoint and that the membership of each translated interval in every \(A_j\) is constant and matches its central vertex. This is possible because none of the listed vertices is on an arc endpoint. Define \(\Psi\) on \(I+z-x\) to equal \(\psi(z)\) for each support vertex, and zero elsewhere. All nonzero labelled differences are then exactly the translates of those in (7). In particular
$$
\|\Psi\|_2^2=|I|\sum_z|\psi(z)|^2,\qquad
\|D^*\Psi\|^2=|I|E(\psi).
\tag{8}
$$
For any \(u\in\mathcal K\), equality along the finitely many translated paths shows \(u(s+z-x)=u(s)\) for almost every \(s\in I\) and all support vertices \(z\). The first identity in (7) therefore implies \(\langle\Psi,u\rangle=0\). The functions in (8) lie in \(\mathcal K^\perp\), and their derivative norm divided by their nonzero norm tends to zero as \(R\to\infty\). The closed-range criterion fails, completing necessity.

## 4. Four sources whose range opens at half the round-trip time

Take the four positions \(0,b,d-b,d\) with \(0<b<d/2\), and put \(\ell=cT\), \(\alpha=2b\). The inner rotation shifts are \(\alpha\) and \(-\alpha\). Reorient every \(-\alpha\) edge: it becomes an \(+\alpha\) edge starting on \(A_3-\alpha=A_2-d\). The graph is therefore a single rotation with edges starting on \(A_2\cup(A_2-d)\), which consists of two translates by a half period of arcs of length \(\ell\) when \(\ell<2d\).

If \(b/d\) is irrational and \(\ell<d\), the omitted edge-start set contains an open interval \(J\). Minimality of irrational rotation gives a uniform number of forward iterates needed to enter \(J\): the inverse images of \(J\) by nonnegative powers cover the circle, and a finite subcover suffices. The same is true backward. Every component is then a consecutive finite run with a uniform length bound, so the range is closed. If \(b/d\) is irrational and \(\ell\ge d\), all \(+\alpha\) edges are present up to a null set. The components are infinite rotation orbits almost everywhere. The kernel \(\mathcal K\) consists precisely of constants by ergodicity, and (1) shows that the physical range is dense in \(\mathcal A_T\) and nonclosed. The density follows from \(\overline{\operatorname{ran}D}=\mathcal K^\perp\), using the lift (2). When \(b/d\) is rational all the components have uniformly bounded size at every time, so the range is closed.

In particular \(T=d/c\) is already in the dense, nonclosed regime for the symmetric irrational placement, whereas the three-source closure transition in the source is at \(2d/c\). At time \(d/c\) the two supported rotations combine to cover all edges of one full irrational rotation.

**Prior scope.** The source proves the supported equation (3), closedness for three sources below the round trip, and arbitrary-size long-time Fourier closedness. The graphing literature relates a gradient gap to a closed range using Cheeger or Hilbert-space criteria. The finite translations, commuting-shift ball bound and locally stable arcs here give the concrete bounded-cardinality criterion and a physical all-time quotient lift, with an explicit short-time irrational example. The theorem classifies closedness for all finite placements; it does not assert general uniqueness of physical controls or exact least norm in the nonclosed regimes. [Original range theorems](https://arxiv.org/pdf/2611.33568v1#page=4), [graphing gap comparison](https://www.math.tifr.res.in/~mahan/Cheeger.pdf).
