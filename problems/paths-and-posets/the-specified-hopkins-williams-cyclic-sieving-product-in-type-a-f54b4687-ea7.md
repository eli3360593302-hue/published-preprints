# The specified Hopkins–Williams cyclic sieving product in type A

[Read the full proof](../../proof-notes/2026-12-01/paths-and-posets/the-specified-hopkins-williams-cyclic-sieving-product-in-type-a-f54b4687-ea7.md)

**Independently checked answer**

## Original problem

For the positive root poset of type A_n, ordinary jeu-de-taquin promotion on linear extensions (ordinary staircase SYT) exhibits cyclic sieving for (1−q²)(1−q⁴)…(1−q^{n(n+1)}) lim_{m→∞}Cat(W,m;q), and that product lies in N[q].

All n≥1. Ordinary staircase, with abstract cyclic action of order n(n+1). Other coincidental types are closed in the source and are excluded from the residual research obligation.

[Hopkins Order polynomial product formulas and poset dynamics arXiv:2006.01568v6 Conj.4.9 p.13, ascribed to Nathan Williams for type A; original q-multi-Catalan definition §3.3.](https://arxiv.org/pdf/2006.01568v6#page=13)

## Result

The type $A_n$ degrees are $2,\ldots,n+1$ and the Coxeter number is $n+1$. The multi-Catalan product of Hopkins §3.3 gives

$$
f_n(q)=\frac{\prod_{j=1}^{N}(1-q^{2j})}
{\prod_{1\le i\le j\le n}(1-q^{i+j})}.
\tag{1}
$$

Indeed, in its formal limit the multiplicity of $1-q^t$ in the denominator after cancellation is $A(t)-A(t-n-1)$, where $A(t)$ counts the integers in $[2,n+1]$ at most $t$ of the same parity as $t$. This gives $\lfloor t/2\rfloor$ for $2\le t\le n+1$, and $n+1-\lceil t/2\rceil$ for $n+2\le t\le 2n$, and zero outside these ranges. These are precisely the multiplicities of $i+j=t$ with $1\le i\le j\le n$. For $t\ge2n+3$, both terms are complete parity counts. If $n+1$ is even the parities coincide, and if $n+1$ is odd the two parity counts are equal.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
