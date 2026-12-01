# WNT 024:18, subquestion 2. Additive relations and early maximal windows for squarefree moduli

**Independently checked answer**

## Original problem

Find an inclusive notion handling even numbers k of prime factors which generalizes the centered additive-permutation structure used to study position of first longest runs of non-coprimes for squarefree thin moduli n. Can the structure also be used to study the problem for arbitrary squarefree n>1?

Thin means k=omega(n) is strictly less than every prime factor; its maximal run length is k. General squarefree moduli have no thinness or parity requirement and can have maximal length different from k. The original notes some even thin moduli have least witnesses near n/2.

[https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=6](https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=6)

## Result

Let $n=\prod_{i=1}^k p_i$ be squarefree and $L$ be a positive integer. A covering vector $d=(d_i)$ consists of $d_i\bmod p_i$ such that the residue classes $d_i+p_i\mathbb Z$ cover $\{0,\ldots,L-1\}$. Write $E_i$ for the CRT projector at $p_i$. A start $s\bmod n$ gives a witness if and only if $d_i\equiv-s\bmod p_i$ is such a vector. Thus the exact position maps for the start and center are

$$
S(d)=-\sum_i E_i d_i\bmod n,\qquad
C(d)=S(d)+(L-1)/2\bmod n.
\tag{1}
$$

The center is regarded on the real circle $\mathbb R/n\mathbb Z$; when $L$ is even its representatives are half-integers. Integer coefficients $z_j$ with $\sum_j z_j=0$ give

$$
\sum_j z_j d^{(j)}=0\quad
\text{coordinatewise modulo the respective primes}
\quad\Longrightarrow\quad
\sum_j z_j C(d^{(j)})=0\bmod n. \tag{2}
$$

This preserves actual linear relations between positions even in the half-integer case. More explicitly, in the thin case at $L=k$, selecting $d_i$ in $\{0,\ldots,k-1\}$ gives the permutations of these offsets by the first paper's proof. If $L=k$ is odd, write $a_i=d_i-(k-1)/2$. These centered integral coordinates give the linear version $C=-\sum_i E_i a_i\bmod n$; ordinary integer additive triples are exactly allowed instances of this map. For even $k$ the centered offsets are half-integers, and an equality of two such offset vectors' sum with a third is impossible. Balanced equations persist. For example, in any permutation of the $k$ offsets use two transpositions of disjoint pairs of coordinates. The unchanged permutation, the two single swaps and the double swap are four distinct admissible vectors. The unchanged plus double-swapped vector equals the sum of the two singly swapped vectors. By (2) the four distinct valid centers satisfy the same equation modulo $n$. This example works for every even $k\ge4$; for $k=2$ the two offset permutations already give the exact two-center representation and its reflection.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
