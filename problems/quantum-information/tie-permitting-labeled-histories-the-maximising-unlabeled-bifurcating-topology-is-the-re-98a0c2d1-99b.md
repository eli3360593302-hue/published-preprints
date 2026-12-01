# Tie-permitting labeled histories: the maximising unlabeled bifurcating topology is the recursive U_n^* with t=2^{⌊log2((n−1)/3)⌋+1}

**Independently checked answer**

## Original problem 1

For every integer n >= 2, consider all rooted bifurcating unlabeled topologies with n leaves. For any leaf labeling of such a topology, call a tie-permitting labeled history a surjective map from its n-1 internal nodes to {1,...,z}, for some ceil(log_2 n) <= z <= n-1, such that whenever internal node u is strictly descended from internal node v, its assigned event satisfies f(u)<f(v); thus incomparable internal nodes may be assigned the same event. Is the unique topology maximizing the total number of these histories, summed over all permissible z, the recursively defined topology U_n^*, where U_2^* is the two-leaf topology and, for n >= 3, U_n^*=U_t^* op U_{n-t}^* with t=2^{floor(log_2((n-1)/3))+1}?

As stated (ties allowed only between incomparable nodes).

[Section 3.2.3, Conjecture 14(i)](https://arxiv.org/abs/2511.16799v1)

## Original problem 2

For all integers r>=2 and n=1+w(r-1), w>=1, among strict rooted r-furcating unlabeled topologies on n leaves, the unique maximizer of the total number of tie-permitting labeled histories is the uniform-weight Huffman topology specified by Theorem 19.

Every internal vertex has exactly r children. On any one leaf labeling, a history is a surjection from internal vertices onto a linearly ordered event set, strictly increasing toward ancestors. Sum across every admissible event count. No label multiplicity weighting or permission to treat fixed event counts as proved.

[arXiv:2602.07426v1 §7 Conjecture 20(i), in conjunction with §6 Theorem 19](https://arxiv.org/html/2602.07426v1#S7)

## Result

### The unique binary maximizer of tie-permitting labeled histories

If $e_T(z)$ counts strict surjections to $z$ ordered labels, then $q_T(j)=\sum_z\binom{j}{z}e_T(z)$: choose the set of occupied labels and apply the unique order-preserving relabeling. Since $\sum_{j\ge0}2^{-j-1}\binom{j}{z}=1$ for each $z\ge0$,

$$
\sum_z e_T(z)=\frac12\sum_{j\ge0}2^{-j}q_T(j).
$$

The right side is a positive weighted sum, so the pointwise maximum is sufficient for the original objective. If $T\not\simeq T_n$, use the established tie-free optimum (source Theorem 7, from Hammersley–Grimmett) to get $e_T(n-1)<e_{T_n}(n-1)$. Therefore the difference $q_n(j)-q_T(j)$ is a polynomial of degree $n-1$ with strictly positive leading coefficient. It is positive for sufficiently large $j$ and nonnegative everywhere in the weighted sum. This proves strict inequality of the totals, hence uniqueness. This operation does not give an inequality for the individual binomial coefficients $e_T(z)$.

Evidence · Proof checked independently within the stated scope.

### The unique total-history maximizer for full trees of every arity

Let $e_T(z)$ count surjective strict assignments onto $\{1,\ldots,z\}$. Given the occupied label set of size $z$ in a palette of size $j$, compressing it to its ranks is a bijection with these assignments. Thus $q_T(j)=\sum_{z=0}^{w}\binom{j}{z}e_T(z)$. The geometric series identity $\sum_{j=z}^{\infty}2^{-j-1}\binom{j}{z}=1$ gives

$$
\underbrace{\sum_{z=0}^{w}e_T(z)}_{\text{original total}} =
 \sum_{j\ge0}2^{-j-1}q_T(j). \tag{6}
$$

The sum converges for a finite tree, since $q_T$ has polynomial growth. Every coefficient on the right is positive. For a distinct shape $T$, Theorem 19 states $e_T(w)<e_{U_n}(w)$, since $w$ occupied labels give exactly the histories with no simultaneous events. The leading coefficient of $q_T$ is $e_T(w)/w!$. Therefore the already nonnegative difference $q_n(j)-q_T(j)$ is strictly positive at sufficiently large integer $j$. Equation (6) is then strict as well. This proves the complete unique maximum of Conjecture 20(i).

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
