# Computing the exact $k$-metric antidimension of trees is NP-hard

[Research question card](../../../problems/open-systems/computing-the-exact-k-metric-antidimension-of-trees-is-np-hard-501d78a7-ca3.md)

## Original problem

Let T=(V,E) be a finite undirected tree, let d denote its shortest-path distance, and let k be any integer in {1,...,kappa(T)}, where kappa(T) is the largest integer for which T has a kappa(T)-antiresolving set. A set S subseteq V is a k-antiresolving set if k is the largest integer such that, for every u in V\S, there are at least k-1 distinct vertices x in V\(S union {u}) satisfying d(u,v)=d(x,v) for every v in S; define adim_k(T) to be the minimum cardinality of a k-antiresolving set of T. Since every k in {1,...,kappa(T)} is guaranteed to admit such a set in a tree, is there an algorithm that, given T and k, computes adim_k(T) in time polynomial in |V|?

[Section 6](https://arxiv.org/abs/2304.00849)

## Result

The classes outside $S$ are precisely the nonempty depth layers of the omitted branches. All outside paths to $S$ pass through $o$, and the distance coordinate to $o$ distinguishes the depths. Let $s$ be the number of omitted selectable branches. The size of the depth-one class is $q+2+s$; all depths up to $L$ have at least this many vertices. Thus if $s<q$, the depth-one class is too small. If $s>q$, all these early layers exceed $k$ and every late layer has at least $1+2s>k$, so the attained minimum is strictly larger than $k$. Necessarily $s=q$. At this value the depth-one class has size exactly $k$; at depth $L+j$, the class size is

$$
1+2q+\#\{i:E_i\text{ omitted and }u_j\in E_i\}=k-1+\#\{i:E_i\text{ omitted and }u_j\in E_i\}.
$$

It is at least $k$ for every $j$ exactly when these $q$ sets cover all $3q$ elements. Because each set has exactly three elements, this is an exact cover. Conversely, from an exact cover, include $o$ and every selectable branch except the $q$ representing the cover. The budget holds and the same counts give minimum $k$.

## Proof and verification

Original question: Fernández–Kuziak–Muñoz-Márquez–Yero, [Scientific Reports 13 (2023), 18516, final discussion in §6](https://www.nature.com/articles/s41598-023-40165-x), [arXiv:2304.00849](https://arxiv.org/abs/2304.00849). The decision problem $\operatorname{adim}_k(T)\le B$ is NP-complete, even on trees that have only one vertex of degree greater than four and on instances satisfying the source's promise that some exact $k$-antiresolving set exists. Thus a polynomial-time computation for arbitrary input $k$ would imply $P=NP$. Conversely, if $P=NP$, a polynomial decision routine and binary search over the cardinality give exact computation on the promised instances.

For a proper nonempty $S$, partition $V(T)\setminus S$ by equality of the ordered distance vectors to $S$. The source's exact $k$ is the minimum size of a nonempty equivalence class, since it is the largest integer meeting all class lower bounds. The decision problem belongs to NP: compute distances and verify that minimum and the cardinality of the proposed $S$. An empty $S$, if allowed, has one class of size $|V(T)|$ and is irrelevant to the instances below.

## Tree structure

An exact $k$-antiresolving set for $k\ge2$ induces a connected subtree. Indeed a vertex $u$ between two members $s,t$ of $S$ and outside $S$ is a singleton class: any vertex with its distances to $s,t$ would have the distance sum $d(s,t)$, hence lie on the path $s$ to $t$ at the same position. For connected $S$, if $u\in S$ has any outside neighbors, those neighbors are exactly the class with signature $(1+d(u,s))_{s\in S}$, since paths from an outside neighbor to $S$ enter at $u$, and distance to $u$ itself must be one. In particular, a vertex of degree less than $k$ that belongs to $S$ forces all its neighbors into $S$.

## Reduction from Exact Cover by 3-Sets

Take a universe of $3q$ elements, $q\ge2$, and a list of $m$ three-element sets, asking whether some $q$ of them exactly cover the universe. Restriction to $q\ge2$ and a nonempty input list preserves NP-hardness (smaller or empty instances are decidable directly). Use
$$
 k=2q+2.
$$
If necessary duplicate one input set until $m\ge k$. Copies cannot create a new exact cover because two copies of a nonempty set overlap.

The tree has one center $o$ and a collection of branches, each a component after deleting $o$. Order the universe as $u_1,\ldots,u_{3q}$. Choose $L$ so that $2^L-1>1+m(L+9q)$ with $2^L$ polynomial in $m+q$, for example $L=2\lceil\log_2(20(m+q+1))\rceil$, and put $H=L+3q$.

* Each input set $E_i$ is represented by one selectable branch. It has a path with one vertex at every depth $1,\ldots,L$. At depth $L+1$ the path splits into two spines, which continue through depth $H$. At depth $L+j$ there is one additional leaf exactly if $u_j\in E_i$, attached to a vertex of the preceding depth (at $L$ attach it to the last vertex of the original path, later attach it to one spine). Thus depths $L+j$ have $2+1_{u_j\in E_i}$ vertices. The branch size is at most $L+9q$, and all its vertices have degree at most four.
* Add $q+2$ other branches. Each starts as a full binary tree of height $L-1$ with its root at depth one from $o$, so it has at least one vertex at every depth through $L$, and $2^L-1$ vertices. In one of these branches extend one depth-$L$ leaf by a single path to depth $H$. It contributes exactly one vertex at each depth beyond $L$. All noncentral degrees in these branches are at most three.

Set the cardinality budget $B=1+\sum_{i=1}^m|E_i\text{ branch}|$. The construction explicitly lists polynomially many vertices: each of the $q+2$ binary trees has $2^L-1=O((m+q)^2)$ vertices. Because $k>4$, a nonempty feasible $S$ contains the center (propagate from any of its vertices) and consists of the center and some whole branches. No binary-tree branch fits the budget, so every such branch is outside $S$ for every candidate of size at most $B$.

The classes outside $S$ are precisely the nonempty depth layers of the omitted branches. All outside paths to $S$ pass through $o$, and the distance coordinate to $o$ distinguishes the depths. Let $s$ be the number of omitted selectable branches. The size of the depth-one class is $q+2+s$; all depths up to $L$ have at least this many vertices. Thus if $s<q$, the depth-one class is too small. If $s>q$, all these early layers exceed $k$ and every late layer has at least $1+2s>k$, so the attained minimum is strictly larger than $k$. Necessarily $s=q$. At this value the depth-one class has size exactly $k$; at depth $L+j$, the class size is
$$
 1+2q+\#\{i:E_i\text{ omitted and }u_j\in E_i\}=k-1+\#\{i:E_i\text{ omitted and }u_j\in E_i\}.
$$
It is at least $k$ for every $j$ exactly when these $q$ sets cover all $3q$ elements. Because each set has exactly three elements, this is an exact cover. Conversely, from an exact cover, include $o$ and every selectable branch except the $q$ representing the cover. The budget holds and the same counts give minimum $k$.

Finally, independently of the answer to the cover instance, there is an exact $k$-antiresolving set in the constructed tree: take all vertices except the union of any $k$ selectable branches. These exist by duplication, and the class sizes are $k$ up to depth $L$ and at least $2k$ afterwards. Thus the reduction proves NP-hardness even with the original existence promise, not via an artificial no-solution case.

## Source and scope

The source explicitly leaves complexity for trees with arbitrary $k$ open in the published discussion and cites general-graph NP-hardness from [Chatterjee et al., arXiv:1602.01365](https://arxiv.org/abs/1602.01365) and other work. Those unrestricted reductions do not establish a tree result. The present reduction exploits an exact class-size minimum and uses branches in a tree with a single high-degree center. Algorithms for the $k$-metric dimension, the truncated metric dimension, and the $k$-multiset antidimension have different signature or class requirements. This reduction has unbounded input $k$ and does not decide complexity for any fixed $k$.
