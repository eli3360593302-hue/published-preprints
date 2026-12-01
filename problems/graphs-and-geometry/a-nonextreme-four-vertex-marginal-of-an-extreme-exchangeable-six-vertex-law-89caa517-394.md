# A nonextreme four-vertex marginal of an extreme exchangeable six-vertex law

**Independently checked answer**

## Original problem

For every pair of integers 4 <= m < n, let L_k be the set of simple labeled graphs with vertex set [k] = {1,...,k}, and let E_k be the simplex of exchangeable probability distributions on L_k (equivalently, distributions constant on each graph-isomorphism class); its vertices are the uniform distributions p_[U] on the labeled graphs isomorphic to an unlabeled k-vertex graph U. Define Pi_n^m:E_n -> E_m by Pi_n^m(p)(H) = sum_{G in L_n: G[m] = H} p(G) for H in L_m, where G[m] is the subgraph induced by [m]. Is Pi_n^m(p_[U]) a vertex of the image polytope Pi_n^m(E_n) for every unlabeled n-vertex graph U? (The conjecture is restricted to m >= 4; the paper notes that it fails when m = 3 and n = 4.)

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 2, Consistent Models and Exchangeability; quote: "The previous example has led us to conjecture that, for 4 ≤ m < n, each vertex of E_n is mapped into a vertex of Π^m_n(E_n)."](https://arxiv.org/abs/1709.03885)

## Result

Lauritzen, Rinaldo and Sadeghi, *On Exchangeability in Network Models*, Journal of Algebraic Statistics 10(1), 85–114 (2019), §2, p. 90, paragraph after Example 6. The same question appears in [arXiv:1709.03885](https://arxiv.org/pdf/1709.03885#page=5), p. 5. For every pair of integers $4\le m<n$, does the coordinate restriction $\Pi_n^m$ map every vertex of the simplex $\mathcal E_n$ of vertex-exchangeable $n$-vertex graph laws into a vertex of its image $\Pi_n^m(\mathcal E_n)$? Graphs are simple and may be disconnected. The original compares with the image polytope and gives its own counterexample only for $m=3,n=4$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
