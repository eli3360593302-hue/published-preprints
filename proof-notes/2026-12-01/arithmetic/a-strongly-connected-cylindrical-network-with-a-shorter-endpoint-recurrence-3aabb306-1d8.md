# A strongly connected cylindrical network with a shorter endpoint recurrence

[Research question card](../../../problems/arithmetic/a-strongly-connected-cylindrical-network-with-a-shorter-endpoint-recurrence-3aabb306-1d8.md)

## Original problem

For every strongly connected planar cylindrical network whose quotient edge weights are algebraically independent and every integer r>=1 and ordered pair of r-vertices u,v of the lift, is Q_N^e_r the minimal recurrence polynomial of the signed disjoint-path-family sum f(ell) from u to permutations of v+ell*g in Theorem 2.3? The polynomial has roots the r-fold products of distinct positions in the full root multiset of Q_N, including multiplicities. Minimality is for eventual annihilators over the stated coefficient field.

The periodic lift must satisfy Definitions 3.3 and 4.11, including finitely many quotient vertices and edges, every returning nonempty path advancing by a positive number of periods, equivariant planar embeddings, and strong connectivity of the directed quotient. Definition 2.2 requires pairwise distinct lifted vertices within each endpoint tuple. Weights within each orbit are constant and weights of different edge orbits are algebraically independent. No specialization or exclusion of eventually zero endpoint experiments is printed.

[https://arxiv.org/pdf/1704.05160v3#page=30](https://arxiv.org/pdf/1704.05160v3#page=30)

## Result

This refutes the full universal assertion of Galashin–Pylyavskyy Conjecture 6.5, including if a recurrence is required to have positive degree, or the endpoint sequence is required to be nonzero. The counterexample has $r=2$, three pairwise disjoint winding cycles, independent quotient edge weights, distinct endpoints within a common period, and a nonzero initial path sum followed by an identically zero tail.

## Proof and verification

**Scope.** This refutes the full universal assertion of Galashin–Pylyavskyy Conjecture 6.5, including if a recurrence is required to have positive degree, or the endpoint sequence is required to be nonzero. The counterexample has \(r=2\), three pairwise disjoint winding cycles, independent quotient edge weights, distinct endpoints within a common period, and a nonzero initial path sum followed by an identically zero tail.

The source is [Galashin–Pylyavskyy, arXiv:1704.05160v3, p.30, Conjecture 6.5](https://arxiv.org/pdf/1704.05160v3#page=30), also in the [IMRN version of record, §6](https://academic.oup.com/imrn/article/2019/13/4047/4468737). Theorem 2.3 uses the sequence \(f(\ell)\) obtained by summing weights of vertex-disjoint path tuples from a fixed lifted \(r\)-vertex \(u\) to each permutation of \(v+\ell g\), with the sign of the permutation. Its planar recurrence supplier is the exterior polynomial \(Q_N^{[e_r]}\). Conjecture 6.5 adds strong connectivity of the projected finite graph \(N\) and algebraic independence of all quotient edge weights, and asserts that the supplier is minimal for these sequences.

## 1. Explicit lift, embedding and independent weights

The strip is \(\mathbb R\times[-2,2]\), with period vector \(g=(8,0)\). On each of the three horizontal rows \(y=0,1,2\), put vertices \((i,y)\) for \(i\in\mathbb Z\) and edges \((i,y)\to(i+1,y)\). In the fundamental interval \(0\le x<8\), put the four directed vertical edges
\[
(1,0)\to(1,1),\quad (2,1)\to(2,2),\quad
(3,2)\to(3,1),\quad (4,1)\to(4,0).
\]
Repeat these edges every period. The only other vertices and edges, again repeated every period, are two directed routes
\[
\begin{aligned}
(5,0)&\ \longrightarrow\ u_1=(6,-1)\ \longrightarrow\
v_1=(13/2,-1/2)\ \longrightarrow\ (7,0),\\
(5,0)&\ \longrightarrow\ u_2=(6,-2)\ \longrightarrow\
v_2=(13/2,-1)\ \longrightarrow\ (7,0).
\end{aligned}
\]
Use straight segments for every edge. The four vertical segments join adjacent horizontal rows at distinct integer abscissae. The interiors of the additional routes lie below row 0 in \(5<x<7\). In \(5<x<6\), their two incoming segments have distinct slopes and only meet at \((5,0)\). In \(6<x<7\), their outgoing routes lie on two distinct lines through \((7,0)\), meeting only there. The points \(v_i\) subdivide these latter routes without creating crossings. The translates of these extra routes are in disjoint open bands of abscissae. This verifies equivariance and the no-intersection condition of Definition 4.11, including absence of other vertices in edge interiors.

Every directed edge has nonnegative \(x\)-increment. At any given abscissa, at most one edge with zero \(x\)-increment is present, so a nonempty path returning to a translate of its starting vertex must use an edge with positive \(x\)-increment. Its shift is therefore a positive multiple of \(g\). All degrees are finite, and there are 28 vertex orbits and 34 edge orbits. Assign a distinct indeterminate \(w_e\) to each edge orbit, use it on all its translates, and take \(K=\mathbb Q(w_e:e\text{ an edge orbit})\). This verifies algebraic independence and the lift conditions of Definition 3.3.

In the quotient each horizontal row is a directed cycle visiting all its row vertices. The four vertical edges connect the rows in both directions between each adjacent pair. Each extra-route vertex is reachable from row 0 through \((5,0)\) and reaches row 0 through \((7,0)\). Therefore the quotient is strongly connected, which is the source's strong-connectivity condition.

## 2. The exterior polynomial's degree

Each horizontal row cycle winds once. The three cycles are vertex disjoint, so \(d=\deg Q_N\ge3\). Every nonempty quotient cycle uses a seam edge: follow its lift from one vertex to the positively shifted translate and cross a vertical seam \(x=15/2+8j\). Exactly three edge orbits cross a seam, one horizontal edge from each row. In a vertex-disjoint family distinct cycles cannot share a seam edge. In fact across any arc of one simple quotient cycle each seam edge orbit is used at most once. Thus the total winding of any vertex-disjoint family is at most 3 and \(d=3\). In Definition 4.11 planarity also gives that each simple quotient cycle winds once, as in the paper's Proposition 4.12.

By equation (2.3), \(Q_N^{[e_2]}(t)\) has one factor \(t-\gamma_i\gamma_j\) for each of the three pairs of root positions \(1\le i<j\le3\) of \(Q_N\). It has degree 3 independently of root coincidences or signs. The algebraically independent weights also give a nonzero constant coefficient of \(Q_N\): the three row cycles contribute a monomial with positive coefficient to the \(r=3\) term of (2.2), and every other contribution to that coefficient has the same sign. No zero-root convention reduces the degree.

## 3. The original signed sequence has smaller order

Take \(r=2\) with the indicated \(u=(u_1,u_2)\) and \(v=(v_1,v_2)\). All four endpoints are distinct and lie in the displayed period. For \(\ell=0\), the unique disjoint path family consists of the edges \(u_1\to v_1\) and \(u_2\to v_2\), and uses the identity permutation. In fact the outgoing edge from \(u_i\) is uniquely \(u_i\to v_i\), and any subsequent step passes beyond \(x=13/2\). The signed sum is \(f(0)=w_{u_1\to v_1}w_{u_2\to v_2}\ne0\).

For \(\ell\ge1\), every terminal vertex \(v_j+\ell g\) is strictly to the right of \((7,0)\). Whichever terminal is assigned to either starting vertex, its path must start with the two edges \(u_i\to v_i\to(7,0)\), because these are the unique outgoing choices up to that point. The two paths therefore share \((7,0)\). There are no disjoint families for either permutation. Thus \(f(\ell)=0\) for all \(\ell\ge1\).

Over \(K\) the monic minimal eventual annihilator is \(1\). If degree-zero recurrences are excluded, \(t\) is a monic recurrence polynomial of degree 1 that works even from \(\ell=0\), because \(f(\ell+1)=0\) for every \(\ell\ge0\). Both conventions give strictly smaller degree than 3. This refutes C6.5 with all its printed preconditions. Its positive-degree variant also fails without any use of a zero-length path or an identically zero sequence.

## 4. Prior scope

The exact [TrueTuring preregistration #27701](https://github.com/the-omega-institute/trureturing/issues/27701) fixes the original quantifiers and notes the potential role of a zero tail, with no complete construction, proof, or linked pull request in the public record inspected. The witness here has a nonzero first term and shows a strict degree discrepancy under either recurrence convention. The latest [Pylyavskyy arXiv:2611.29860v1, Theorem 1.2](https://arxiv.org/html/2611.29860v1) treats coefficientwise Pólya frequency of the winding-cycle sums. [Angarone arXiv:2312.09385v2](https://arxiv.org/abs/2312.09385) characterizes totally nonnegative block-Toeplitz weight matrices and derives interlacing. These concern the polynomial or transfer representation, while the witness concerns a specific endpoint readout. It leaves the existence of the recurrence in Theorem 2.3 intact.
