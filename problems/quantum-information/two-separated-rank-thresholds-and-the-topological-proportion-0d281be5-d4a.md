# Two separated rank thresholds and the topological proportion

**Result with limited scope**

## Original problem

For each finite set X with |X|=n, let M_n be the number of Moore collections on X (collections of subsets closed under arbitrary intersections), let S_n be the number of strong model structures on the preorder P(X), where “strong” means that if g∘f is an acyclic cofibration then f is an acyclic cofibration and if g∘f is an acyclic fibration then g is an acyclic fibration, and let T_n be the number of those strong model structures that are topological, i.e. arise from a pair of topologies (T_1,T_2) on X whose closure operator Cl for T_1 and interior operator Int for T_2 satisfy, for all U,V⊆X: Cl(Int(U))=Int(Cl(U)); if U⊆Int(V) and Cl(U)⊆V, then Cl(U)⊆Int(V); and if U⊆V, Cl(U)=Cl(V), and Int(U)=Int(V), then U=V. Is it true that, as n→∞, S_n/M_n^2→0 and T_n/S_n→0?

[Section 4.2](https://arxiv.org/abs/2512.22518)

## Result

Salch–Singh arXiv:2512.22518v1 §4.2, last sentence after (11). For every $n\ge3$, writing $m=\lfloor n/2\rfloor$,

$$
2^{2\binom{n}{m+1}}\le S_n\le M_n^2,\qquad
 \frac{T_n}{S_n}\le 2^{2n^2-2\binom{n}{m+1}}.
$$

Consequently $T_n/S_n\to0$ and $\log_2 S_n\sim 2\binom n{\lfloor n/2\rfloor}$. The other conjectured limit $S_n/M_n^2\to0$ remains open here. This is one limited result on the two-conjunct original.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
