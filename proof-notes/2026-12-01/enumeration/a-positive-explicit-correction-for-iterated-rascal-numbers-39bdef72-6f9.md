# A positive explicit correction for iterated rascal numbers

[Research question card](../../../problems/enumeration/a-positive-explicit-correction-for-iterated-rascal-numbers-39bdef72-6f9.md)

## Original problem

Prove the determinant E(n,k,j)=R_j(n,k)R_j(n−2,k−1)−R_j(n−1,k)R_j(n−1,k−1) is nonnegative on all meaningful interior cells, give explicit formula if possible and settle boundary convention. Strict legal negative example would refute.

n≥2, 0≤k≤n, j≥1. Generalized rascal array with R_j(n,k)=∑_{r=0}^j binom(k,r)binom(n−k,r), exact definitions from JIS. Inclusive endpoint typography must be handled using original boundary values, not taken alone as disproof.

[Gibbs and Miceli, JIS 27 (2024) 24.8.2, last Conj.25, compared with Fleron and the generalized binary model.](https://cs.uwaterloo.ca/journals/JIS/VOL27/Miceli/miceli9.pdf#page=20)

## Result

Equation (1) holds with an explicit $E\ge0$ throughout the displayed range $n\ge2,0\le k\le n,j\ge1$, including the boundary values of the paper. The fraction in the original form holds at every interior position $1\le k<n$, and the outer entries are the separately prescribed $1$'s. In the interior the correction is a positive integer, grows strictly with the cap until saturation, and equals $1$ at $j=1$.

## Proof and verification

**Original scope.** [Amelia Gibbs and Brian K. Miceli, *Two Combinatorial Interpretations of Rascal Numbers*, JIS 27 (2024), 24.8.2, Conjecture 25](https://cs.uwaterloo.ca/journals/JIS/VOL27/Miceli/miceli9.pdf#page=20). The question asks for a nonnegative integer \(E(n,k,j)\) in
\[
R^{(j)}_{n,k}R^{(j)}_{n-2,k-1}
=R^{(j)}_{n-1,k}R^{(j)}_{n-1,k-1}+E(n,k,j).
\tag{1}
\]

**Scope.** Equation (1) holds with an explicit \(E\ge0\) throughout the displayed range \(n\ge2,0\le k\le n,j\ge1\), including the boundary values of the paper. The fraction in the original form holds at every interior position \(1\le k<n\), and the outer entries are the separately prescribed \(1\)'s. In the interior the correction is a positive integer, grows strictly with the cap until saturation, and equals \(1\) at \(j=1\).

Let \(a=k\), \(b=n-k\), and \(F_j(a,b)=R^{(j)}_{a+b,a}\). Using the iterated rascal sum in the primary sources,
\[
F_j(a,b)=\sum_{r=0}^j\binom a r\binom b r,
\tag{2}
\]
where a binomial with lower entry outside \(0,\ldots,a\) or \(0,\ldots,b\) is zero. It also follows directly from the binary interpretation. A word with \(r\) ascents has \(r\) positive zero runs followed by positive one runs, an optional initial one run and an optional final zero run. Distributing the \(a\) ones and \(b\) zeros over the respective run lengths gives the two factors in (2).

For \(a,b\ge1\), set \(P(c)_r=\binom c r\) for \(0\le r\le j\). The determinant with row arguments \(a-1,a\) and column arguments \(b-1,b\) of \(F_j\) is exactly \(E\). Apply Cauchy–Binet to the product with rows \(P(a-1),P(a)\) and columns \(P(b-1)^\mathsf{T},P(b)^\mathsf{T}\). The contribution from \(0\le r<s\le j\) is the product of the two integer minors
\[
D_c(r,s)=
\binom{c-1}{r}\binom c s-\binom{c-1}{s}\binom c r
=\frac{s-r}{c}\binom c r\binom c s
\quad(c=a,b).
\]
The last equality follows from \(\binom{c-1}{r}=(c-r)\binom c r/c\), with the zero convention also covering \(r>c\). Hence the requested correction is
\[
\boxed{
E(n,k,j)=\frac{1}{k(n-k)}
\sum_{0\le r<s\le j}(s-r)^2
\binom k r\binom k s
\binom{n-k}{r}\binom{n-k}{s} }\qquad(1\le k<n).
\tag{3}
\]
Each product \(D_aD_b\) is a nonnegative integer. The term \(r=0,s=1\) equals one in (3), and the new terms obtained at each increase of \(j\) are nonnegative, with the pair \(0,j\) contributing strictly positively whenever \(1\le j\le\min(a,b)\). For \(j\ge\min(a,b)\) there are no further terms and (2) is the Vandermonde sum \(\binom{a+b}{a}\). In that case (3) simplifies to \(ab\binom{a+b}{a}^2/((a+b)^2(a+b-1))\).

For \(k=0\) and \(k=n\), extend (3) by \(E=0\). The two products in (1) are both zero there, by the paper's Theorem 18 out-of-range convention and edge values. The correction is forced on this range by the cross-multiplied identity. The printed quotient has zero denominator at the two edges, so those values are taken from the original separately prescribed boundary.

The same expansion gives the rectangular version of the identity suggested by the original Theorem 5. For \(0\le\ell\le a\) and \(0\le u\le b\), replace the two first row/column arguments by \(a-\ell,b-u\). The determinant again sums products of Pascal minors. For \(0\le c<d\) and \(r<s\) with \(s\le c\), the ratio \(\binom d r/\binom c r\) increases with \(r\), since successive ratios are \((d-r)/(c-r)\). When \(s>c\), the second term of the minor is zero, and when \(r>c\) both terms are zero. This proves nonnegativity for all such rectangular offsets. The \(r=0,s=1\) term alone equals \(\ell u\), recovering the correction in the authors' Theorem 5 when \(j=1\).

[Gregory–Kronholm–White, *Iterated rascal triangles*](https://doi.org/10.1007/s00010-023-00987-6) and the original Gibbs–Miceli article supply (2) and study other triangle identities and row sums. The integer expansion (3) applies the standard Cauchy–Binet identity to the exact proposed correction. The original Theorem 18 is an additive recurrence, and the original Theorem 5 has \(j=1\). Exact conjecture, determinant and accession searches disclosed no prior formula for the same uniform multiplicative correction.

Pinned attachments (SHA-256):
