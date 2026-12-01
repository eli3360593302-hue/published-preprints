# Exact minimum pencil size for the first PSD derivative cone

**Independently checked answer**

## Original problem

For each integer n >= 2, let S_+^{n,(1)}=Lambda_+(E_{n-1},I_n) be the closed hyperbolicity cone of E_{n-1}(X), the (n-1)st elementary symmetric polynomial in the eigenvalues of X in S^n. The paper gives the size d=binom(n+1,2)-1 spectrahedral representation S_+^{n,(1)}={X in S^n : B(X) succeq 0}, where B_1,...,B_d is any basis of the trace-zero matrices in S^n and B(X)_{ij}=tr(B_i X B_j). Does S_+^{n,(1)} admit a spectrahedral representation of size r<binom(n+1,2)-1; that is, do there exist r-by-r real symmetric matrices A_1,...,A_m such that, after identifying S^n with R^m by linear coordinates x, S_+^{n,(1)}={X: sum_i A_i x_i succeq 0}?

[Section 3.2, Questions](https://arxiv.org/abs/1707.09150v2)

## Result

The squaring map on $\mathbb S^n$ has derivative $Z\mapsto YZ+ZY$ at $Y\in T$. Each coefficient $t_i+t_j$ is nonzero in an eigenbasis: for $i=1<j$ it is $-S+t_j<0$, and the other cases have immediate strict sign. This derivative is invertible. By the inverse function theorem the square map is a local diffeomorphism in the full space around each $Y\in T$. Therefore its restriction maps a local patch of $T$ to an embedded $(m-2)$-dimensional smooth manifold of uniquely exposed points of $D$. This manifold is contained in the rank-one image $\mathcal U_L$ for every other representation. Consequently

$$
m-2\le s-1\le r-1,\qquad r\ge m-1.
$$

Evidence · Sharp result checked independently within the stated scope.

[Browse topics](../README.md)
