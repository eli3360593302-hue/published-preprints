# Closed orbit relations characterize chaos of continuous composition operators

[Research question card](../../../problems/open-systems/closed-orbit-relations-characterize-chaos-of-continuous-composition-operators-8de8a8b2-420.md)

## Original problem

Characterize Devaney chaos of C_phi on C(X,E). In particular, does every continuous injective strongly run-away self-map phi of a separable locally compact metric space give dense periodic points in C(X,E)?

C(X,E) has compact-open topology, X separable locally compact metric, E any nonzero normed space, phi:X→X continuous; strong run-away means for every compact K all sufficiently late iterates are disjoint from K. No assumption phi open, onto, proper, or a global topological embedding. Devaney chaos in source is transitivity plus dense periodic points.

[Javaheri arXiv:2611.08320v1 §6 Question 6.4; Definition 1.1 and Theorems 1.5–1.6](https://arxiv.org/html/2611.08320v1#S6)

## Result

Let $X$ be any separable locally compact metric space, $E\ne\{0\}$ any real or complex normed space, and $\varphi:X\to X$ continuous. For each $p\geq1$, let $R_p$ be the smallest closed equivalence relation on $X$ containing every pair $(x,\varphi^p x)$. Then $C_\varphi$ is Devaney chaotic on $C(X,E)$ with the compact-open topology exactly when $\varphi$ is injective and run-away and $\bigcap_{p\geq1}R_p=\Delta_X$. In particular, any continuous injective strongly run-away symbol has dense periodic functions, with no openness hypothesis. In that case any continuous assignment on one compact subset extends exactly to a periodic function on $X$.

## Proof and verification

**Scope.** Let \(X\) be any separable locally compact metric space, \(E\ne\{0\}\) any real or complex normed space, and \(\varphi:X\to X\) continuous. For each \(p\geq1\), let \(R_p\) be the smallest closed equivalence relation on \(X\) containing every pair \((x,\varphi^p x)\). Then \(C_\varphi\) is Devaney chaotic on \(C(X,E)\) with the compact-open topology exactly when \(\varphi\) is injective and run-away and \(\bigcap_{p\geq1}R_p=\Delta_X\). In particular, any continuous injective strongly run-away symbol has dense periodic functions, with no openness hypothesis. In that case any continuous assignment on one compact subset extends exactly to a periodic function on \(X\).

**Original question.** Mohammad Javaheri, [arXiv:2611.08320v1, §6 Question 6.4](https://arxiv.org/html/2611.08320v1#S6), asks for a characterization of Devaney chaos on \(C(X,E)\), and explicitly asks whether the strong run-away implication for periodic density survives without openness of the symbol. Both statements above hold on the original class. In the paper, Devaney chaos means topological transitivity and dense periodic points, even when \(E\) is not separable.

## 1. Exact extension from compact stages of a closed equivalence relation

Let \(R\) be any closed equivalence relation on \(X\). For compact \(K\subset X\) write \(Y_K=K/(R\cap K^2)\) and \(q_K:K\to Y_K\). This is a compact metrizable space. In fact a quotient of a compact Hausdorff space by a closed equivalence relation is compact Hausdorff and its quotient map is closed. To see second countability here, choose a countable basis for the compact metric space \(K\). For each finite union \(U\) of basis sets, use \(Y_K\setminus q_K(K\setminus U)\). When a class is contained in the preimage of an open neighborhood in \(Y_K\), its compactness allows \(U\) to cover that class and lie inside the preimage. This gives a countable base, so compact Hausdorff metrizability applies.

Take a compact exhaustion \(K\subset L_1\subset \operatorname{int}L_2\subset L_2\subset\cdots\), with \(L_j\subset\operatorname{int}L_{j+1}\) and union \(X\). The inclusion \(K\to L_1\), and then each \(L_j\to L_{j+1}\), induces a continuous injective map on the corresponding \(Y\)'s, because the equivalence relation is the restriction of the very same \(R\) throughout. Each of these maps is a closed embedding by compact Hausdorffness. Given continuous \(g:Y_K\to E\), apply Dugundji extension successively to obtain continuous maps \(g_j:Y_{L_j}\to E\) which agree on the smaller compact quotients. The functions \(g_j\circ q_{L_j}\) fit to one continuous \(G:X\to E\), because every point has a neighborhood in some \(L_j\). Every \(R\)-related pair appears in a common \(L_j\), so \(G\) is constant on \(R\)-classes. Thus any continuous \(g\) on \(Y_K\) extends in this way.

The mild topological facts and Dugundji theorem used here apply with any normed target, even incomplete. Javaheri's Lemmas 2.3–2.4 state the compact exhaustion and the relevant extension theorem.

## 2. The full criterion

The relation \(R_p\) exists as the intersection of all closed equivalence relations containing the graph of \(\varphi^p\). Every \(p\)-periodic \(G\in C(X,E)\) satisfies \(G\circ\varphi^p=G\), and its equality relation is closed and contains that graph. Thus \(G\) is constant on \(R_p\)-classes. Conversely constancy on those classes implies \(p\)-periodicity.

If the periodic functions are dense, any two distinct points are separated by one of them. Choose a continuous function with different values at the two points (for example a scalar distance-ratio times a nonzero vector in \(E\)), and approximate on that two-point compact. The preceding observation proves \(\bigcap_pR_p=\Delta_X\).

Conversely assume \(\bigcap_pR_p=\Delta_X\). The relations \(R_{k!}\) decrease, since if \(p\) divides \(q\), every equivalence relation containing the graph of \(\varphi^p\) contains the graph of \(\varphi^q\). The factorial family has the same intersection as all \(R_p\). Fix a compact \(K\), a function \(f\in C(X,E)\), and a tolerance \(\varepsilon>0\). By compactness of \(K^2\) and decreasingness of the relations, for every \(\delta>0\) there is \(p=k!\) such that

$$
(u,v)\in R_p\cap K^2\quad\Longrightarrow\quad d(u,v)<\delta .
\tag{1}
$$

Indeed, violation for all \(k\) gives nested nonempty closed subsets of \(K^2\) at distance at least \(\delta\), a contradiction to the diagonal intersection. Choose \(\delta\) so that \(d(u,v)<\delta\) on \(K\) implies \(\|f(u)-f(v)\|<\varepsilon/2\).

For each \(a\in Y_K\) using \(R=R_p\), pick one point \(x_a\) in its class. The entire class of \(a\) lies in

$$
V_a=\{u\in K:\|f(u)-f(x_a)\|<\varepsilon/2\}.
$$

By closedness of \(q_K\), the open set \(U_a=Y_K\setminus q_K(K\setminus V_a)\) contains \(a\) and its preimage is contained in \(V_a\). Choose a finite such cover of \(Y_K\) and a partition of unity \((\rho_i)\) subordinate to it. Then \(g=\sum_i\rho_i f(x_{a_i})\) is a continuous \(E\)-valued function on \(Y_K\), and \(\|g\circ q_K-f\|_K\leq\varepsilon/2\). Apply the extension in §1 to obtain a globally \(p\)-periodic \(G\) with the same approximation. This proves periodic density. Javaheri's Theorem 1.5(1) supplies topological transitivity exactly for injective run-away symbols, giving the full statement about Devaney chaos.

## 3. Strong run-away gives exact interpolation without openness

Suppose \(\varphi\) is continuous, injective and strongly run-away. For fixed \(p\), the equivalence relation \(S_p\) generated by the pairs \((x,\varphi^p x)\) says that one point is a nonnegative multiple-of-\(p\) iterate of the other. One way to see transitivity is to express each same-class pair as \(\varphi^{pa}x=\varphi^{pb}y\) for nonnegative integers \(a,b\), and cancel the smaller power by injectivity.

To see \(S_p\) is closed, suppose \((u_j,v_j)\in S_p\) converges to \((u,v)\). All these points and limits lie in one compact. Run-away at all sufficiently large times makes the possible time differences from \(u_j\) to \(v_j\) in either direction bounded. One time difference and direction therefore occur on a subsequence, and continuity of that fixed iterate shows \((u,v)\in S_p\). Thus \(R_p=S_p\).

For each compact \(K\), choose \(p\) so large that \(\varphi^t(K)\cap K=\varnothing\) for all \(t\geq p\). Then \(R_p\cap K^2=\Delta_K\). Since the quotient \(Y_K\) is just \(K\), the extension in §1 gives a \(p\)-periodic continuous function which agrees with any given continuous assignment on \(K\). The proof uses the forward iterate and compact relations, so no topological inverse or openness assumption is required.

## 4. The distinction from mixing on general metric spaces

Here is a chaotic nonmixing example in the original continuous category, showing why the general criterion need not imply strong run-away. Let \(N_j=\sum_{i=1}^j i!\), and in \(\{0,A,B\}^{\mathbb Z}\) take all configurations with one marker \(A\) or \(B\), or with exactly two markers \(A\) at \(i\) and \(B\) at \(i+N_j\) for some \(i\in\mathbb Z,j\geq1\). Denote this space by \(X\) and use the left shift \(\varphi\). Adding the zero configuration makes a closed subset of the compact product: in any convergence limit with two markers their positions are eventually fixed and so is the admissible gap. All limits with one marker are already present. Thus \(X\) is open in a compact metric space and \(\varphi\) is a homeomorphism.

For any compact \(K\subset X\), there is \(M\) such that each of its configurations has a marker in \([-M,M]\). These conditions provide an increasing open cover of \(K\). If a translate at time \(n>2M\) also belongs to \(K\), the two windows must use different markers, so \(n\) is within \(2M\) of some \(N_j\). The gaps between consecutive \(N_j\) tend to infinity, giving run-away. There are infinitely many returns to one compact set, however. Put a pair with its \(A\) at \(0\) and gap \(N_j\) in this set, also its time-\(N_j\) image and the one-marker limits of both sequences. This proves failure of strong run-away.

For \(p=m!\), set \(r_m=N_{m-1}\bmod m!\), with \(m\geq3\). There is a closed equivalence containing the graph of \(\varphi^p\) described as follows. Among two-marker configurations it identifies those with the same gap and the same \(A\)-position modulo \(p\). Among single markers it identifies same-type equal position residues, and pairs the single-\(A\) residue \(a\) with the single-\(B\) residue \(a+r_m\) modulo \(p\). It has no classes mixing two-marker configurations with single-marker configurations. Indeed two-marker configurations are isolated, so if one endpoint in a convergent sequence of related pairs is two-marker in the limit, its gap and relevant residue are eventually fixed; the other endpoint has the same finite gap and must retain both markers to converge in \(X\). Otherwise both endpoints are single-marker limits. Two-marker pairs with gap diverging yield single-\(A\) residues determined by the \(A\)-positions and single-\(B\) residues differing from those by \(N_j\equiv r_m\) for all sufficiently large \(j\). This gives exactly the permitted single-marker pairings in the limit. Pairs of singles also pass their fixed positions to limits. These checks prove closedness.

Each \(R_{m!}\) is contained in this closed relation. Their intersection is diagonal, since distinct fixed positions of the same type separate for large \(m!\), and for opposite single-marker types any fixed difference eventually fails the residue test. In fact \(N_{m-1}\to\infty\) and \(m!-N_{m-1}\to\infty\), since \(N_{m-1}\leq2(m-1)!\). The criterion now gives Devaney chaos, and Javaheri's Theorem 1.5(3) gives nonmixing. The space is not locally connected at its one-marker configurations, so this example and the smooth implication of #27036 have different domains.

## Source comparison

The exact statements used from Javaheri are Theorem 1.5(1),(3) and Lemmas 2.3–2.4. Theorem 1.6 obtains dense periodic points for open injective strongly run-away symbols by patching along forward saturation. It does not treat the non-open case. The quotient of a closed relation on each compact stage, and the compatible extensions through these stages, avoid needing that saturation to have open images. The source version and searches by the exact arXiv identifier, openness/periodic-density wording, orbit quotients and formalization repositories located no same-contract prior characterization or removal of openness.
