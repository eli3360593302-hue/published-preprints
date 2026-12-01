# Exact Euler tour enumeration in the permutation-overlap graph

**Independently checked answer**

## Original problem

Determine exact numbers of Eulerian complete cycles in G(n), up to rotation of edge list and with edge labels kept, for every n≥1. Give an explicit special-to-this-graph formula analogous to De Bruijn graphs; examine the small-prime-factor heuristic.

G(n) has vertices S_n and labeled edges indexed by S_{n+1}, endpoints standardized prefix and suffix of length n. Parallel edges and loops remain distinct. Euler tour uses every edge exactly once.

[Question 8.3, physical p15 arXiv v2, publisher JCTA DOI 10.1016/j.jcta.2014.09.004.](https://arxiv.org/pdf/1310.1520v2#page=15)

## Result

The rotation on $S_n$ has $M$ cycles of length $n$, including the trivial case $n=1$. Thus $R^n=I_N$ and $\det(xI_N-R)=(x^n-1)^M$. For $x^n\ne1$, Sylvester's determinant identity gives

$$
\begin{aligned}
\det(xI_N-A_n)
&=(x^n-1)^M\det\bigl(I_M-Q(xI_N-R)^{-1}P\bigr)\\
&=\det K_n(x),\\
K_n(x)&=(x^n-1)I_M-\sum_{j=0}^{n-1}x^{\,n-1-j}B_j.
\end{aligned}
\tag{2}
$$

Here the resolvent is the finite geometric sum divided by $x^n-1$. Polynomial equality extends (2) to every $x$. The common row and column sum of $K_n(x)$ is

$$
k_n(x)=(x^n-1)-n(1+x+\cdots+x^{n-1})
=(1+x+\cdots+x^{n-1})(x-q).
\tag{3}
$$

At $x=q$, $K_n(q)$ is a weighted directed Laplacian. The off-diagonal entries are nonpositive, and the $B_0$ term ensures strong connectivity when $M>1$. The integer matrix

$$
L_n=q^{-1}K_n(q)
\tag{4}
$$

has the same properties. Its integrality follows since every term in (2) except $-I_M-B_{n-1}=-(n+1)I_M$ is divisible by $q$. Let $\kappa_n$ denote any common principal cofactor of $L_n$, and put $\kappa_n=1$ when $M=1$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
