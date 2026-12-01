# Rank-one recovery requires more than linearly many Gaussian measurements in tensor order

**Source-version scope under review**

## Original problem

For every d,n,r in N and epsilon in (0,1), let x_0 in R^{n x ... x n} be any tensor of rank at most r, let A_1,...,A_m in R^{n x ... x n} have independent standard-Gaussian entries, and set b_i=<A_i,x_0>_F. Is there a high-probability recovery threshold m_0=O(rdn) such that, whenever m>=m_0, x_0 is recovered with probability at least 1-epsilon from the constraints <A_i,x>_F=b_i by minimizing either the tensor nuclear norm, whose unit ball is the convex hull of Frobenius-unit rank-one tensors, or a theta-body relaxation of that nuclear-norm ball? In particular, can this O(rdn) scaling improve on the O(n^{ceil(d/2)}) threshold obtained for equal-size tensors by matricization?

[Introduction, Conjecture 3](https://arxiv.org/abs/2504.08911v1)

## Result

Let $\delta=\delta(C_d)=\mathbb E\|\operatorname{proj}_{C_d}G\|_F^2$. By the polar-cone decomposition of $G$, each $\langle G,u\rangle$ for $u\in C_d$ of norm one is at most $\|\operatorname{proj}_{C_d}G\|_F$. The squared width lower bound implies $\delta\ge c_1^2 d\log d$. The kernel of an $m\times2^d$ standard Gaussian measurement matrix with $m<2^d$ is a uniformly random subspace of codimension $m$, almost surely. Apply Amelunxen–Lotz–McCoy–Tropp [*Living on the edge*](https://tropp.caltech.edu/papers/ALMT14-Living-Edge-preprint.pdf), Theorems 6.1 and 7.1 with their $\lambda=\delta/2$. Their transition-width square $\omega(C_d)^2=\min(\delta(C_d),\delta(C_d^\circ))$ is at most $\delta$, so their probability factor in Eq. (6.1) is at most $4\exp(-\delta/48)$. If $m\le\delta/2$, they conclude

$$
\mathbb P\{C_d\cap\ker A\ne\{0\}\}\ge1-4e^{-\delta/48}.
$$

The same event produces the strict feasible competitor (2) for the exact norm and for every $p=2$ relaxation. This proves the stated lower bound, adjusting the universal constant $c$ to satisfy both the dimension and the probability inequality. Taking any putative fixed constant for $m=\lceil C_\epsilon rdn\rceil$ at fixed $\epsilon$ and choosing $n=2,r=1,d$ large contradicts the proposed guarantee even for this one specified signal. A simultaneous guarantee for all rank-one signals therefore fails as well.

Evidence · Author result awaiting independent confirmation.

Original O constant uniformity in d not established from source.

[Browse topics](../README.md)
