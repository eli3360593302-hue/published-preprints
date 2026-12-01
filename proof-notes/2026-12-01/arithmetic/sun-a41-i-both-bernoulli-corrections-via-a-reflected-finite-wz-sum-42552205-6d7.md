# Sun A41(i), both Bernoulli corrections via a reflected finite WZ sum

[Research question card](../../../problems/arithmetic/sun-a41-i-both-bernoulli-corrections-via-a-reflected-finite-wz-sum-42552205-6d7.md)

## Original problem

For each prime p>3, let S_N=sum k=0..N (10k^2+6k+1) binom(2k,k)^5/(-256)^k. Then S_(p-1)=p^2-(7/6)p^5 B_(p-3) mod p^6 and S_((p-1)/2)=p^2+(7/3)p^5 B_(p-3) mod p^6.

Every prime p>3. Both half and full cutoffs, and the stated p^6 modulus and Bernoulli coefficients.

[Open Conjectures on Congruences 0911.5665v59, p.34, A41(i); 2019 journal C31(ii)](https://arxiv.org/pdf/0911.5665v59#page=34)

## Result

Both formulas of Sun arXiv:0911.5665v59 p.34, A41(i), equivalently 2019 Conjecture 31(ii), for every prime $p>3$, with the original cutoffs and modulus $p^6$.

## Proof and verification

**Scope.** Both formulas of Sun arXiv:0911.5665v59 p.34, A41(i), equivalently 2019 Conjecture 31(ii), for every prime \(p>3\), with the original cutoffs and modulus \(p^6\).

Let \(m=(p-1)/2\), \(B=B_{p-3}\), \(b_k=\binom{2k}{k}\), and \(P(k)=10k^2+6k+1\). The conclusions are
\[
\sum_{k=0}^{p-1} \frac{P(k)b_k^5}{(-256)^k}\equiv p^2-\frac76 p^5 B,\qquad
\sum_{k=0}^{m} \frac{P(k)b_k^5}{(-256)^k}\equiv p^2+\frac73 p^5 B\pmod{p^6}.
\]
At \(p=5\) the sums at the full and half cutoffs have residues 9400 and 12525 modulo 15625 respectively, equal to the two right sides using \(B_2=1/6\). These residues follow by computing the five rational terms with denominator \((-256)^k\) inverted modulo 15625. Below take \(p>5\).

## Exact polynomial identity

Define \(C_k=(-1)^k b_k/(k!)^4\), \(A_k(s)=5k^2+6ks+2s^2\), and \(S_N(s)=\sum_{k=0}^N C_k(s)_k^4 A_k(s)\). The original sum to \(N\) is \(2S_N(1/2)\). The Guillera–Zudilin WZ pair, in the polynomial normalization of #27188, gives
\[
S_N(s+1)-S_N(s)=R_N(s),\qquad
R_N(s)=2(2N+1)C_N(N+1+2s)(s+1)_N^4. \tag{1}
\]
For verification, the forward difference of summand \(k\) is \(R_k(s)-R_{k-1}(s)\) with \(R_{-1}=0\). At \(k=0\) both equal \(2(1+2s)\). For \(k\ge1\), use \(C_k/C_{k-1}=-2(2k-1)/k^5\) and the polynomial identity
\[
(s+k)^4\{A_k(s+1)-2(2k+1)(k+1+2s)\}-s^4 A_k(s)=k^5(k+2s).
\]
The roots of the fourth-power factor in \(R_N\) give \(R_N(-N-1-s)=-R_N(s)\). Thus \(S_N(-N-s)\) has the same forward difference as \(S_N(s)\). Their difference is constant and vanishes at \(s=-N/2\). In particular, at \(N=p-1\),
\[
S_{p-1}(s)-S_{p-1}(-p-s)=R_{p-1}(-p-s). \tag{2}
\]

## Coefficients at zero for the full cutoff

Write \(h_i=\sum_{j=1}^{p-1}j^{-i}\), \(H_{k-1}=\sum_{j=1}^{k-1}j^{-1}\). Sun's harmonic congruence is \(h_1\equiv -p^2 B/3\bmod p^3\) (quoted in Remark 5.1 of the source noted below). Reversal in \(p\) and \(h_3\equiv0\bmod p\) give \(2h_1\equiv -p h_2\bmod p^3\), hence \(h_2\equiv 2pB/3\bmod p^2\).

In the polynomial ring over the \(p\)-integral rationals, for \(N<p\) and indeterminate \(a\),
\[
S_N(pa)\equiv 2p^2 a^2+5p^4a^4 T_N+p^5a^5 V_N\pmod{p^6},
\]
\[
T_N=\sum_{k=1}^N\frac{(-1)^k b_k}{k^2},\qquad
V_N=\sum_{k=1}^N(-1)^k b_k\left(\frac{6}{k^3}+\frac{20H_{k-1}}{k^2}\right).
\tag{3}
\]
This uses \((pa)_k=(pa)(k-1)!(1+paH_{k-1}+\cdots)\) and keeps the linear part of \(A_k\). For \(N=p-1\), simplify
\[
R_N(x)=p b_p (p+2x)\prod_{j=1}^{p-1}(1+x/j)^4.
\]
Here \(b_p=2\prod_{j=1}^{p-1}(1+p/j)\equiv 2(1-\tfrac23 p^3 B)\bmod p^4\), and for \(x=-p(1+a)\) the product is \(1+4xh_1-2x^2 h_2\bmod p^4\), by expanding its formal logarithm through cubic degree. Consequently
\[
R_N(-p-pa)\equiv -2p^2(1+2a)
 +\frac43p^5B(1+2a)(1+2a+2a^2)\pmod{p^6}.
\]
Inserting (3) in (2), the \(a^5\) coefficient first gives \(2 V_{p-1}=0\bmod p\). The fourth-power difference is \(a^4-(1+a)^4=-(1+2a)(1+2a+2a^2)\), so after its cancellation
\[
5T_{p-1}\equiv -\tfrac43 pB\pmod{p^2},
\qquad V_{p-1}\equiv0\pmod p,\qquad
2S_{p-1}(p/2)\equiv p^2-\tfrac16 p^5B\pmod{p^6}. \tag{4}
\]
All comparisons are of polynomial coefficients, with no inference from finite function values over \(\mathbb F_p\).

## Return at both cutoffs

Sum (1) at \(s=j+1/2\), \(0\le j<m\). For the full cutoff, the factors of \((s+1)_{p-1}\) represent all residues except \(s\bmod p\). The unique nonunit factor is exactly \(p/2\), and the product of the others is \(-1/s\bmod p\). Hence
\[
 R_{p-1}(s)\equiv \frac{p^5}{4s^3}\pmod{p^6},\qquad
 \sum_{j=0}^{m-1} (j+1/2)^{-3}\equiv
 -\sum_{j=1}^m j^{-3}\equiv 2B\pmod p.
\]
The first equality of sums follows by reflecting the odd residues into the even ones, and the second from Faulhaber's formula with exponent \(p-4\), using \(B_{p-3}(1/2)=(2^{4-p}-1)B\). The doubled boundary thus subtracts \(p^5B\) from (4), proving the full cutoff.

For \(N=m\) the product \((s+1)_m\) again contains \(p/2\), and the unit factors reduce to \((-1)^{m-1-j}j!(m-1-j)!\). After division by \(p^5\), the variable part of the contribution \(R_m(j+1/2)\) is \((m+2+2j)(j!(m-1-j)!)^4\). Pairing \(j\) with \(m-1-j\) adds the linear factors to \(2p\). This also handles a fixed index because 2 is a unit. Therefore \(S_m(1/2)\equiv S_m(p/2)\bmod p^6\).

The upper terms of \(V_{p-1}\) vanish modulo \(p\). For \(1\le j\le m\), factorial reflection gives \(b_{p-j}/p\equiv -2/(j b_j)\bmod p\). Indeed \((2p-2j)!/p\equiv -(p-2j)!\equiv-1/(2j-1)!\) and \((p-j)!^2\equiv 1/((j-1)!)^2\). It follows that
\[
T_{p-1}-T_m\equiv 2p\sum_{j=1}^m\frac{(-1)^j}{j^3 b_j}
\equiv -4pB\pmod{p^2}
\]
by Sun, arXiv:1111.4988v4, Theorem 1.1 equation (1.1), valid for \(p>5\). Now (3) at \(a=1/2\) and (4) give \(2S_m(1/2)\equiv p^2+(-1/6+5/2)p^5B\equiv p^2+(7/3)p^5B\), as required.

## Sources and reused step

- [Sun A41(i), printed p.34](https://arxiv.org/pdf/0911.5665v59#page=34) and [2019 Conjecture 31(ii), p.27](https://www.researchgate.net/publication/336577970_Open_Conjectures_on_Congruences) are the same two claims.
- [Guillera–Zudilin, Theorem 2 and its WZ pair](https://arxiv.org/pdf/1004.4337v3) and [Mao, Theorem 1.1 and (2.1)](https://arxiv.org/pdf/1909.13173) prove the lower precision at \(r=1\). Neither supplies the specified \(p^6\) Bernoulli terms. [Tauraso, Theorem 4.2](https://arxiv.org/pdf/0906.5150) separately implies the value of \(T_{p-1}\). [Sun, (1.1)](https://arxiv.org/pdf/1111.4988v4#page=3) supplies the upper-to-half comparison. [Sun, Remark 5.1](https://www.sciencedirect.com/science/article/pii/S0022314X11001211/pdf#page=18) is a source for the harmonic residue.
- Reused from #27188 v4511 are (1) and its exact reflection. There it returns a differentiated half-cutoff congruence. Here (2) is applied coefficientwise at the full cutoff, where it also kills the specific fifth-degree combination \(V_{p-1}\); the resulting two \(p^6\) returns pay their distinct boundaries above.
- Direct modular replay of the two original sums at all primes \(5\le p\le79\) agreed. It serves as an arithmetic check.
