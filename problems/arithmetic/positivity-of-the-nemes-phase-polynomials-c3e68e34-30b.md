# Positivity of the Nemes phase polynomials

**Independently checked answer**

## Original problem

With t_0(x)=x and t_n(x)=((n+1)/(n+x+1))(x)_{2n+2}−Σ_{k=1}^n((x)_{2k+1}/(k+x))t_{n−k}(x), every nonzero coefficient of t_n(x) is positive (n≥0).

(x)_m rising factorial; t_n monic of degree 2n+1 with integer coefficients (shown in the source).

[Appendix A, conjecture after Table 1](https://arxiv.org/abs/2412.19174v2)

## Result

Call a nonempty permutation indecomposable if it preserves no nonempty proper initial segment. Every permutation decomposes uniquely at all of its preserved initial segments into an ordered sequence of indecomposable permutations on consecutive intervals. Relabel each interval in increasing order. Width and number of cycles add, and there is only one allocation of the labels to consecutive intervals of prescribed lengths. Therefore, with $I(z)$ the weighted ordinary series for indecomposables,

$$
U(z)=\frac{1}{1-I(z)},\qquad \log U(z)=\sum_{j\geq1}\frac{I(z)^j}{j}.
$$

All coefficients on the right are nonnegative. At size $N=2n+1$, the $x$-degree of each term is at most $N$, with no constant term. For $1\leq s<N$, take a cycle of length $N-s+1$ containing both $1$ and $N$ and fix the unused $s-1$ elements. Every initial segment containing $1$ and invariant under this permutation must contain $N$. This gives a contribution to $x^s z^N$ in $I(z)$ itself. For $s=N$, the singleton term $xz$ in $I$ yields $x^N z^N/N$ from $I^N/N$, including $N=1$. The exact identity for $t_n$ now proves the stated support and positivity. The source's recurrence already shows integrality.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
