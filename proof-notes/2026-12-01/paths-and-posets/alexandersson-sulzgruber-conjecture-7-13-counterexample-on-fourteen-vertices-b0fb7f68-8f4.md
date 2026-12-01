# Alexandersson–Sulzgruber Conjecture 7.13 · counterexample on fourteen vertices

[Research question card](../../../problems/paths-and-posets/alexandersson-sulzgruber-conjecture-7-13-counterexample-on-fourteen-vertices-b0fb7f68-8f4.md)

## Original problem

For every finite oriented graph G without loops or multiple edges and every composition alpha of its vertex count, in the expansion omega G_G(x;q+1) = sum_alpha c^G_alpha(q) Psi_alpha(x)/z_alpha, the nonnegative integer coefficient sequence of c^G_alpha(q) is unimodal.

No oriented parallel/antiparallel edges. Use all colorings, ascent exponent in the original directed graph, the substitution q+1 before expansion, the original QSym omega, normalized type-I Psi. S empty. Graphs need not be Dyck, unit interval, or acyclic. Zero coefficient allowed.

[Conjecture 7.13, p.10891 journal, page 34 arXiv PDF; Definition 7.9, Theorem 7.10, eq. (28) caution; differs from chromatic function unimodality and the S-forced vertical-strip problem.](https://arxiv.org/pdf/1807.02460v2#page=34)

## Result

Alexandersson–Sulzgruber Conjecture 7.13 · counterexample on fourteen vertices.

Conjecture 7.13 of [Alexandersson–Sulzgruber, IMRN 2021 (14), 10848–10907](https://doi.org/10.1093/imrn/rnz130), as in [arXiv:1807.02460v2, p.34](https://arxiv.org/pdf/1807.02460v2#page=34), is false. There is an oriented forest with no loops or multiple edges for which the original coefficient $c^G_{\alpha}(q)$ of $\Psi_\alpha/z_\alpha$ in $\omega G_G(\mathbf x;q+1)$ is

$$
2880q^5\big((1+q)^4+4\big),\qquad \alpha=(2,1,1,1,1,2,2,2,2).
$$

Its coefficients at degrees $5,6,7$ are $14400,11520,17280$. The decrease and subsequent increase violate unimodality.

## Proof and verification

**Scope.** Conjecture 7.13 of [Alexandersson–Sulzgruber, IMRN 2021 (14), 10848–10907](https://doi.org/10.1093/imrn/rnz130), as in [arXiv:1807.02460v2, p.34](https://arxiv.org/pdf/1807.02460v2#page=34), is false. There is an oriented forest with no loops or multiple edges for which the original coefficient \(c^G_{\alpha}(q)\) of \(\Psi_\alpha/z_\alpha\) in \(\omega G_G(\mathbf x;q+1)\) is
\[
2880q^5\big((1+q)^4+4\big),\qquad \alpha=(2,1,1,1,1,2,2,2,2).
\]
Its coefficients at degrees \(5,6,7\) are \(14400,11520,17280\). The decrease and subsequent increase violate unimodality.

## 1. Coefficient by ordered pair blocks

Use the paper's graph LLT definition \(G_G(\mathbf x;t)=\sum_{\kappa}t^{\operatorname{asc}_G(\kappa)}\prod_v x_{\kappa(v)}\) over all colorings, where \(u\to v\) contributes an ascent when \(\kappa(u)<\kappa(v)\). In this proof every arc points from a smaller to a larger vertex label. For each coloring, order the vertices \(w=w_1\cdots w_n\) by increasing color, with ties ordered by *decreasing* vertex label. The only obligatory strict inequalities along the sorted colors are at \(\operatorname{Asc}(w)=\{i:w_i<w_{i+1}\}\). Conversely any weakly increasing color sequence along \(w\) strict at these sites has this exact tie sorting. For an arc \(u\to v\), \(u<v\), the strict color ascent occurs precisely when \(u\) is before \(v\) in \(w\): a tied pair is sorted in the opposite direction. Writing \(a(w)\) for the number of these forward arcs gives
\[
G_G(\mathbf x;t)=\sum_{w\in\mathfrak S_n}t^{a(w)}F_{n,\operatorname{Asc}(w)}(\mathbf x).
\]

The involution in §3 of the original paper sends \(F_{n,S}\) to \(F_{n,[n-1]\setminus(n-S)}\), so the descent-site set after \(\omega\) in the preceding summand is \(n-\operatorname{Des}(w)\). By the authors' [Theorem 3.1](https://arxiv.org/pdf/1807.02460v2#page=14), the coefficient of \(\Psi_\alpha/z_\alpha\) of \(F_{n,S}\) vanishes unless \(S\) is \(\alpha\)-unimodal, and is then \((-1)^{|S\setminus S_\alpha|}\), where \(S_\alpha\) denotes the block-boundary positions. For our compositions every part is \(1\) or \(2\); each block then has at most one internal position, so every set \(S\) is \(\alpha\)-unimodal. Put \(\beta=\alpha^{\rm rev}\). Reflection maps the internal positions of \(\alpha\) to those of \(\beta\). Hence at \(t=1+q\) the coefficient is the signed sum of \(t^{a(w)}\) over all words \(w\), with sign \(-1\) for each descent inside an ordered pair block of type \(\beta\).

Group these summands by their ordered blocks of *sets*. Relative order between distinct blocks fixes their cross-block ascent contribution regardless of the order within any block. Within a 2-block \(\{u,v\}\), \(u<v\), summing the increasing and decreasing order with their signs contributes \(1-1=0\) if the two vertices are nonadjacent. If \(u\to v\) is an arc, their signed contribution is \(t-1=q\). Thus if \(\beta\) has \(b\) parts equal to two, the required coefficient is exactly
\[
q^b\sum_{\substack{(B_1,\ldots,B_k)\ {\rm of\ type}\ \beta\\
                         {\rm each\ two\!-\!block\ is\ an\ edge}}}
        (1+q)^{\,\#\{u\to v:\operatorname{block}(u)<\operatorname{block}(v)\}}.
\]
This block argument can also be read from the order-surjection representation of Theorem 5.4, using the opposite orientation after the transpose. The computation here derives the direction and the signs directly from the source's fundamental-basis normalization.

## 2. The forest and the strict valley

Use vertices \(1,\ldots,14\) and arcs
\[
1,2,3,4,5\longrightarrow6,\qquad
7\to8,\quad9\to10,\quad11\to12,\quad13\to14.
\]
The notation on the left means five distinct arcs into the common center. The reversed composition is \(\beta=(2,2,2,2,1,1,1,1,2)\). The five 2-blocks form a matching. At most one edge of the star can appear, and the other four components consist of one edge each. Thus an eligible matching uses all four isolated edges and one of the five star edges. The four remaining star leaves fill the singleton slots in \(4!\) orders. After fixing the star block's position, the four isolated pairs fill the four other pair slots in \(4!\) orders. Each specified position therefore occurs in \(5(4!)^2=2880\) ordered partitions.

When the star pair is in the last slot of \(\beta\), all four singleton leaves occur before its center, so all four remaining arcs are forward. When it is in any of the first four slots, those arcs are all backward, so the cross-arc count is zero. There are no further cross-block arcs. This yields the displayed coefficient and its strict valley. The same construction with \(d\) singleton slots and \(M\) early two-slots gives \((d+1)d!M! \,q^{M+1}((1+q)^d+M)\) for \(2M+d+2\) vertices. The concrete case \(d=M=4\) suffices.
