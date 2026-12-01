# Integrality of Di Yang's Legendre-transformed coefficients

[Research question card](../../../problems/arithmetic/integrality-of-di-yang-s-legendre-transformed-coefficients-571dbe54-b51.md)

## Original problem

Let D=r d/dr, and let m(r)∈Q[[r]] be the formal power series with m(r)=r/24+O(r²) satisfying 9(3+2Dm+6D²m)D³m−3(4Dm+3D²m)D²m−3(1+Dm)Dm=r(8D³m−2Dm+1). For each integer k≥1, define M_k by m(r)=∑_{k≥1}4^{k−1}M_k r^k/(3k+1)!. Integrality of these coefficients away from 2 is known. Is M_k an integer for every k≥1?

The recursion determines M_k uniquely (the coefficient of a_K at order r^K is 27K^3-3K != 0). First values 1,1,8,177,6234,-67965 (source). Companion kappa=2 series C_k: full integrality proved by Z. Huang (per source).

[Appendix A, Example 4 (M=QH(P^2), kappa=3), eqs. (242)-(244): 'We expect that M_k are all integers. This integrality away from 2 has been proved by Zhengfei Huang.'](https://arxiv.org/abs/2311.04200v3)

## Result

Every coefficient $M_k$ in the normalization $m(r)=\sum_{k\ge 1}4^{k-1}M_k r^k/(3k+1)!$ of the formal solution in Example 4 is an integer. In addition, $M_k$ is even for every odd $k>1$. The differential equation in the question fixes the normalization of $m$ and the coefficients.

## Proof and verification

**Scope.** Every coefficient \(M_n\) in the original Eq. (243) is an integer. In addition, \(M_n\) is even for every odd \(n>1\).

[Original source, Di Yang, arXiv:2311.04200v3, Appendix A, Example 4, equations (242)–(244)](https://arxiv.org/html/2311.04200v3#A1). The paper credits Zhengfei Huang for integrality away from 2. The following argument also checks the odd primes directly.

## Exact symmetric recurrence

Write \(m(r)=\sum a_n r^n\) with \(a_n=4^{n-1}M_n/(3n+1)!\), \(M_1=1\), and \(D=r\,d/dr\). In the printed differential equation, the coefficient of \(a_n\) in the linear part on the left is \(27n^3-3n=3n(3n-1)(3n+1)\). The coefficient of \(a_i a_j\) before symmetrizing the quadratic part is
\[
 Q(i,j)=18ij^3+54i^2j^3-12ij^2-9i^2j^2-3ij.
\]
The coefficient on the right at \(n\ge2\) is \((8(n-1)^3-2(n-1))a_{n-1}\), since the \(r\) term contributes only at \(n=1\). Interchanging the two indices in the quadratic sum gives the exact identity
\[
 Q(i,j)+Q(j,i)=6ij(i+j-1)(3i+1)(3j+1).
\]
With \(n=i+j\), the factors \(i(3i+1)\) and \(j(3j+1)\) convert the two factorials \((3i+1)!\), \((3j+1)!\) to \(3(3i-1)!\), \(3(3j-1)!\), respectively, in the denominators. Dividing the whole equation by the linear coefficient and by \(4^{n-1}/(3n+1)!\) now gives
\[
 M_n=\frac{(n-1)(2n-3)(2n-1)}2\,M_{n-1}
     -\frac{n-1}{12}\sum_{\substack{i+j=n\\i,j\ge1}}
                         \binom{3n-2}{3i-1}M_iM_j. \tag{1}
\]
The coefficient of \(a_n\) is nonzero for every \(n\ge1\), so this is the uniquely specified source series. In particular, (1) at \(n=2\) gives \(M_2=3/2-6/12=1\).

## Simultaneous integrality and parity induction

Assume all earlier \(M_i\) are integers and all earlier odd indices \(i>1\) give even values. Each binomial in (1) is divisible by 3, since the last ternary digit of \(3n-2\) is 1 and that of \(3i-1\) is 2. Thus divisibility at 2 is the remaining requirement.

**Odd \(n>1\).** Put \(h=(n-1)/2\). There is no diagonal in the sum. Pairing \((i,j)\) with \((j,i)\) gives integer coefficients in (1), since \((n-1)/6=h/3\) and every binomial is divisible by 3. To check parity, an unordered pair has one odd and one even index. Only the pair with odd index 1 can contribute modulo 2. Reducing (1) modulo 2 thus gives
\[
 M_n\equiv h M_{n-1}\left(1-\binom{3n-2}{2}\right)\pmod 2.
\]
If \(h\) is even this is zero. If \(h\) is odd, \(n\equiv3\pmod4\) and \(3n-2\equiv3\pmod4\), so \(\binom{3n-2}{2}\) is odd. This proves the induction's parity assertion.

**Even \(n\ge4\).** The linear term is integral since \(M_{n-1}\) is even. In the sum in (1), any off-diagonal pair with two odd indices has at least one index above 1, so the product is even. An off-diagonal pair with two even indices has an even binomial because \(3n-2\) is even and \(3i-1\) is odd. Including the symmetry factor 2, either type contributes a multiple of 4. For the diagonal \(i=j=n/2\), if \(i\) is odd then \(i>1\) and \(M_i^2\) is a multiple of 4. If \(i\) is even then \(b=3i-1\) is odd and at least 5. The binary factorial formula gives \(v_2\binom{2b}{b}=s_2(b)\ge2\), since \(b\) has its low bit and at least one other set bit. The sum is therefore divisible by 4 and by 3. This proves integrality for even \(n\) and concludes the induction from \(M_1=M_2=1\).

The exact original differential recursion was checked over the rationals through \(n=400\). The first six values agree with the source. This running check only served to verify normalization and indices.
