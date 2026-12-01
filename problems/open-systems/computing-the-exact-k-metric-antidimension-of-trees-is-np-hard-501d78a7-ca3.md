# Computing the exact $k$-metric antidimension of trees is NP-hard

[Read the full proof](../../proof-notes/2026-12-01/open-systems/computing-the-exact-k-metric-antidimension-of-trees-is-np-hard-501d78a7-ca3.md)

**Independently checked answer**

## Original problem

Let T=(V,E) be a finite undirected tree, let d denote its shortest-path distance, and let k be any integer in {1,...,kappa(T)}, where kappa(T) is the largest integer for which T has a kappa(T)-antiresolving set. A set S subseteq V is a k-antiresolving set if k is the largest integer such that, for every u in V\S, there are at least k-1 distinct vertices x in V\(S union {u}) satisfying d(u,v)=d(x,v) for every v in S; define adim_k(T) to be the minimum cardinality of a k-antiresolving set of T. Since every k in {1,...,kappa(T)} is guaranteed to admit such a set in a tree, is there an algorithm that, given T and k, computes adim_k(T) in time polynomial in |V|?

[Section 6](https://arxiv.org/abs/2304.00849)

## Result

The classes outside $S$ are precisely the nonempty depth layers of the omitted branches. All outside paths to $S$ pass through $o$, and the distance coordinate to $o$ distinguishes the depths. Let $s$ be the number of omitted selectable branches. The size of the depth-one class is $q+2+s$; all depths up to $L$ have at least this many vertices. Thus if $s<q$, the depth-one class is too small. If $s>q$, all these early layers exceed $k$ and every late layer has at least $1+2s>k$, so the attained minimum is strictly larger than $k$. Necessarily $s=q$. At this value the depth-one class has size exactly $k$; at depth $L+j$, the class size is

$$
1+2q+\#\{i:E_i\text{ omitted and }u_j\in E_i\}=k-1+\#\{i:E_i\text{ omitted and }u_j\in E_i\}.
$$

It is at least $k$ for every $j$ exactly when these $q$ sets cover all $3q$ elements. Because each set has exactly three elements, this is an exact cover. Conversely, from an exact cover, include $o$ and every selectable branch except the $q$ representing the cover. The budget holds and the same counts give minimum $k$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
