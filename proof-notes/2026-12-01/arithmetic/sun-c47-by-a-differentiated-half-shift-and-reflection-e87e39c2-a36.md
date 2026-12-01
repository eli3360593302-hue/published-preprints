# Sun C47 by a differentiated half-shift and reflection

[Research question card](../../../problems/arithmetic/sun-c47-by-a-differentiated-half-shift-and-reflection-e87e39c2-a36.md)

## Original problem

P(k)=10k²−6k+1 Q(k)=10k²+6k+1. Infinite k>=1 sum (-256)^k/[k^5 binom(2k,k)^5] times [P(k)(2H_(2k−1)−H_(k−1))−3k+1]=-pi^4/2. Every p>3, half k=0..(p−1)/2 sum binom(2k,k)^5/(-256)^k [Q(k)(2H_(2k)−H_k)+3k+1] ≡p+(14/3)p^4 B_(p−3) mod p^5.

Every p>3, finite half exactly inclusive k=0 and k=(p−1)/2, original signs and Bernoulli convention. Remark45 separate.

[C47 (132)–(133), published paper §4. Real branch also original MO436279 author comment.](https://arxiv.org/html/2210.07238v9#S4)

## Result

Sun arXiv:2210.07238v9 Conjecture 47, (132) and (133) for every prime $p>3$ at the original half cutoff and modulus $p^5$.

## Proof and verification

**Scope.** Sun arXiv:2210.07238v9 Conjecture 47, (132) and (133) for every prime \(p>3\) at the original half cutoff and modulus \(p^5\).

## Real series

Write \(P(j)=10j^2-6j+1\) and \(w_j=(-256)^j/(j^5\binom{2j}j^5)\). The specialization \(x=y=0\) of Hessami Pilehrood and Hessami Pilehrood, Corollary 7, is
\[
2\zeta(3,\alpha)=
\sum_{j\ge1}\frac{(-1)^{j-1}((j-1)!)^4}{\binom{2j-2}{j-1}}\,
\frac{5j^2-6j(1-\alpha)+2(1-\alpha)^2}
     {2(2j-1)(\alpha)_j^4}.
\]
Here \((x)_j=x(x+1)\cdots(x+j-1)\). This is equivalently the \(k=0\) edge in their Theorem 3. On a closed complex disc of radius \(1/4\) around \(\alpha=1/2\), the ratio test is uniform, with successive term ratio in absolute value tending to \(1/4\). The derivatives have the same exponential bound up to a logarithm and a polynomial factor. At \(\alpha=1/2\) the summand is \(-w_jP(j)/2\). Its derivative is
\[
2w_j\left(P(j)(2H_{2j-1}-H_{j-1})-3j+1\right),
\]
using \(\sum_{r=0}^{j-1}1/(r+1/2)=2H_{2j-1}-H_{j-1}\) and the polynomial derivative \(6j-2\). Since \(-6\zeta(4,1/2)=-\pi^4\), this proves (132) as a coefficient consequence of the prior Hurwitz identity.

## Finite polynomial identity

For \(k\ge0\), set
\[
C_k=\frac{(-1)^k\binom{2k}k}{(k!)^4},\quad
A_k(s)=5k^2+6ks+2s^2,\quad
S_N(s)=\sum_{k=0}^N C_k(s)_k^4 A_k(s).
\]
Then
\[
S_N(s+1)-S_N(s)=R_N(s),\qquad
R_N(s)=2(2N+1)C_N(N+1+2s)(s+1)_N^4. \tag{1}
\]
For a direct check let \(R_{-1}=0\). The difference of the \(k\)-th summand is \(R_k-R_{k-1}\). For \(k=0\) this is \(2(s+1)^2-2s^2=2(1+2s)\). For \(k\ge1\), use \(C_k/C_{k-1}=-2(2k-1)/k^5\). The step follows from the polynomial equality
\[
(s+k)^4\{A_k(s+1)-2(2k+1)(k+1+2s)\}-s^4 A_k(s)
=k^5(k+2s),
\]
which follows by expansion. Thus the identity also holds at all zeros of the shifted products. This is the polynomial shift of the Guillera–Zudilin pair printed by Mao in the proof of Theorem 1.1, (2.1).

The roots \(-1,\ldots,-N\) give \(R_N(-N-1-s)=-R_N(s)\). Consequently \(S_N(s)\) and \(S_N(-N-s)\) have the same forward difference. Their difference is constant, and it vanishes at \(s=-N/2\). In particular,
\[
S'_N(s)=-S'_N(-N-s). \tag{2}
\]

## Return to the half cutoff

Let \(m=(p-1)/2\). The original left side of (133) is \(S'_m(1/2)/2\). Indeed \(C_k(1/2)_k^4=(-256)^{-k}\binom{2k}k^5\), \(A_k(1/2)=(10k^2+6k+1)/2\), and \(A_k'(1/2)=6k+2\). The logarithmic derivative of the product is \(4(2H_{2k}-H_k)\).

Differentiate (1) and sum at \(s=j+1/2\), \(0\le j<m\). The factor in \((s+1)_m\) at position \(m-j\) equals \(p/2\), and all other factors are \(p\)-units. In \(R'_m\), derivatives that do not hit this factor have valuation at least five because of the prefactor \(2p C_m\). The remaining terms give
\[
R'_m(j+1/2)\equiv
p^4 C_m(m+2+2j)\big(j!(m-j-1)!\big)^4\pmod{p^5}.
\]
The involution \(j\mapsto m-1-j\) preserves the factorial product and adds the two linear factors to \(4m+2=2p\). The sum is zero modulo \(p^5\), including a possible fixed index by pairing the sum with itself. The differentiated telescope supplies \(S'_m(1/2)\equiv S'_m(p/2)\pmod{p^5}\). By (2), \(S'_m(1/2)=-S'_m(-p/2)\) exactly. Therefore
\[
\frac{S'_m(1/2)}2\equiv\frac{S'_m(p/2)-S'_m(-p/2)}4
\equiv p+\frac54 p^3\sum_{k=1}^m\frac{(-1)^k}{k^2}\binom{2k}k
\pmod{p^5}. \tag{3}
\]
For the last step, the \(k=0\) polynomial is \(2s^2\). For \(k\ge1\), the summand has no degree below four and its degree-four coefficient is \(5(-1)^k\binom{2k}k/k^2\), from the initial factor \(s^4\). Only the odd powers in its derivative survive the subtraction. The higher odd powers have degree at least five. The coefficients are \(p\)-integral since \(k<p\).

Sun's earlier Theorem 1.1, (1.2), gives the sum in (3) as \((56/15)pB_{p-3}\bmod p^2\) for every \(p>5\); multiplying by \((5/4)p^3\) gives exactly (133). The original \(p=5\) case is included separately. The left side is \(28365/2048\) and the right side is \(5+4375/9\), both equal to \(1880\bmod3125\).

## Sources and actual return

- [Sun C47 original (132)–(133)](https://arxiv.org/html/2210.07238v9#S4). The full-tail conjecture in Remark 45 is a separate statement.
- [Hessami Pilehrood–Hessami Pilehrood, Theorem 3 and Corollary 7](https://doi.org/10.37236/2049). The first-derivative real identity also occurs as a question at [MathOverflow #436279](https://mathoverflow.net/questions/436279/new-series-for-zeta5-involving-second-order-harmonic-numbers).
- [Mao, arXiv:1909.13173v1, (2.1) and Theorem 1.1](https://arxiv.org/pdf/1909.13173). The stated congruence at \(r=1\) covers the unweighted sum through modulus \(p^5\). The shifted polynomial pair can be verified directly as in (1).
- [Sun, arXiv:1111.4988v4, Theorem 1.1, (1.2)](https://arxiv.org/pdf/1111.4988v4#page=3). This is the precise smaller binomial sum modulo \(p^2\), for \(p>5\).
- The finite proof uses the polynomial WZ boundary from #27170 along the single-step carrier with \(\alpha=1/2\). Root symmetry and a half-integer step sequence replace the supported full rectangle. The top derivative sum vanishes modulo \(p^5\) by an explicit paired residue, and the reflected average removes the quartic derivative coefficient. The remaining ordinary binomial coefficient evaluation is inherited from Sun (1.2).
