# A strict logarithmic Jacobian bound and nullity of convergent nonpoint limits

**Partial progress**

## Original problem

For every finite set S embedded in ℝ² with Euclidean distance, does π_{1,2}^n(θ) converge to some point mass for Lebesgue-a.e. initial θ on its probability simplex?

At each point sample two iid points with law θ and move to the closer one, breaking ties uniformly. π_{1,2}(θ) is the stationary law of that Markov chain. Iterate on distributions, not sample paths of one fixed chain.

[David J. Aldous, Madelyn Cruz and Shi Feng, 2403.18153v1 Conjecture 7, §6/p.17](https://arxiv.org/abs/2403.18153v1)

## Result

Let p be in the face interior, work on its support of size m, and let q=F(p) be the unique stationary law of the nearest-of-two chain. For current state i, let $A^i_{jk}$ be $+1,0,-1$ when j is respectively closer than, at equal distance to, or farther from i than k. Each $A^i$ is skew-symmetric. Counting the two orders of the samples, including draws both equal and tie breaking, gives

$$
K_{ij}=p_j\{1+(A^i p)_j\}.
$$

Every matrix entry is positive because $K_{ij}\ge p_j^2$. Set $A(q)=\sum_iq_i A^i$, $D_p=\operatorname{diag}(p_i)$, and $r_j=q_j/p_j$. Then $r=\mathbf 1+A(q)p$. If two p yield the same q, subtract these two identities and pair with their difference. The skew part vanishes, whereas the left side becomes strictly negative unless the two p coincide, because each $q_j/p_j$ strictly decreases in $p_j$. Thus F is injective on the face.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
