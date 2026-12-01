# Exact permuton support from dyadic perfect matchings

**Independently checked answer**

## Original problem

Find a more geometric and/or more tractable exact necessary and sufficient characterization of arbitrary closed sets S being the full support of a permuton, improving on the existential shavability criterion.

Any closed S within the unit square, uniform Lebesgue marginals, including singular sets and isolated appendages; exact support, not mere containment.

[Borga–Féray–Winkler, Permutons, arXiv:2611.12104v1 §8.3(5), physical p52, background §3.4 p19; Coscia–Tassy–Winkler 2608.04135v1 Theorem 10 p15.](https://arxiv.org/html/2611.12104v1#S8.SS3)

## Result

Let $S\subseteq[0,1]^2$ be closed. For level $k$, use $N=2^k$ closed axis intervals $I_i=[i/N,(i+1)/N]$, $0\le i<N$. Let $G_k(S)$ be the balanced bipartite graph with an edge $ij$ if and only if $(I_i\times I_j)\cap S\ne\varnothing$. For a closed dyadic rectangle $Q$, define

$$
b_k(Q)=\frac{1}{2^k}\max_{\sigma}\#\bigl\{i:I_i\times I_{\sigma(i)}\subseteq Q\bigr\},
$$

where $\sigma$ ranges over perfect matchings of $G_k(S)$ and $k$ is at least the denominator level of the endpoints of $Q$. Call $Q$ occupied when its interior in the relative topology of the square meets $S$. Rectangles have positive width and height.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
