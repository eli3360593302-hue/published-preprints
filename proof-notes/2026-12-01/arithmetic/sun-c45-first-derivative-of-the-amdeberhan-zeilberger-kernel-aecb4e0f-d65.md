# Sun C45, first derivative of the Amdeberhan–Zeilberger kernel

[Research question card](../../../problems/arithmetic/sun-c45-first-derivative-of-the-amdeberhan-zeilberger-kernel-aecb4e0f-d65.md)

## Original problem

Let P(k)=205k²−160k+32 and Q(k)=205k²+160k+32. Infinite k>=1 sum (-1)^(k−1)[P(k)(H_(2k−1)−H_(k−1))−41k+16]/[k^5 binom(2k,k)^5] equals pi^4/60. For every p>5, full k=0..p−1 sum (-1)^k binom(2k,k)^5[Q(k)(H_(2k)−H_k)+41k+16] ≡16p+64p²H_(p−1) mod p^6.

Every prime p>5 and full p−1. Real sign is (-1)^(k−1) in original paper.

[C45 (127)–(128), published CANT VI p.27–28. MO436279 related early comment uses the opposite real sign.](https://arxiv.org/html/2210.07238v9#S4)

## Result

the exact (127) and (128) in Sun arXiv:2210.07238v9, Conjecture 45. The finite conclusion holds at every prime $p>5$ with the entire range $0\le k\le p-1$.

## Proof and verification

**Scope.** the exact (127) and (128) in Sun arXiv:2210.07238v9, Conjecture 45. The finite conclusion holds at every prime \(p>5\) with the entire range \(0\le k\le p-1\).

Let \(Q(k)=205k^2+160k+32\) and \(P(k)=Q(-k)\). The unweighted pairs used below are those in the proof of Lemma 1 of Kh. and T. Hessami Pilehrood, Electron. J. Combin. 18(2), #P35, pp.18–19. The paper's Theorem 6 gives the related unweighted result. Our real derivative acts on a continuously shifted acceleration index. Our finite derivative acts on the polynomial continuation of the dual argument.

## Real branch

Use the original WZ identity \(F(n+1,k)-F(n,k)=G(n,k+1)-G(n,k)\), and write its first term with the shift \(s=n+x\), \(0\le x\le1/10\), and the alternating sign kept as \((-1)^n\):
\[
 F_x(n,k)=
 (-1)^n\frac{\Gamma(s+1)^6\Gamma(k+s+1)^4}
 {\Gamma(2s+1)\Gamma(k+2s+2)^4}(3s+2k+2).
\]
The corresponding term \(G_x(n,k)\) is the same shift in the published rational companion, with factors
\[
 G_x(n,k)=(-1)^n
 \frac{\Gamma(s+1)^6\Gamma(k+s+1)^4}
 {2\Gamma(2s+2)\Gamma(k+2s+3)^4}\,q(s,k);
\]
\(q\) is the polynomial printed in that lemma. The published WZ relation, after division by common gamma factors, is a rational identity in \(n,k\). Its shift is valid here because all named gamma arguments are positive and raising \(n\) changes the alternating sign in exactly the same way. At \(k=0\), \(q(s,0)=(s+1)^4 P(s+1)\). Thus
\[
 G_x(n,0)=\frac{(-1)^n\Gamma(n+1+x)^{10}}{32\Gamma(2n+2+2x)^5}P(n+1+x).
\]
All relevant limits follow directly from the factors. For fixed \(n,x\), \(G_x(n,k)=O(k^{-4s-3})\) as \(k\to\infty\) since \(q\) has degree at most five in \(k\). To control the far \(F\)-row, split \(\Gamma(k+s+1)/\Gamma(k+2s+2)\) at the intermediate \(\Gamma(k+2n+x+1)\). The first part is \(1/(k+n+x+1)_n\le n!/(2n)!\), the second is \(O((k+2n+1)^{-1-x})\) uniformly. The resulting row sum is bounded by a polynomial in \(n+1\) times \(\binom{2n}{n}^{-5}\). Therefore, taking the \(k\)-limit first,
\[
 \sum_{n\ge0}G_x(n,0)=\sum_{k\ge0}F_x(0,k).
\]
The left series and its first derivative converge uniformly by the same exponential factorial bound. On the right the shifted summands are \(O((k+1)^{-3})\), their first derivatives \(O((k+1)^{-3}(1+\log(k+1)))\), uniformly for this interval. Differentiation from the right at zero is justified.

By \(\Gamma(j)^{10}/(32\Gamma(2j)^5)=1/(j^5\binom{2j}{j}^5)\), the left side after differentiation and multiplication by \(-1/10\) is exactly (127)'s series. The right derivative has individual terms
\[
 F'_0(0,k)=\frac{2}{(k+1)^3}\left(-4H_k-\frac{13}{2(k+1)}\right).
\]
This follows from the gamma derivative and the factor \(3x+2k+2\). Hence the series is \((8\zeta(3,1)+13\zeta(4))/10=3\zeta(4)/2=\pi^4/60\). Here \(\zeta(3,1)=\sum_{j\ge1}H_{j-1}/j^3=\zeta(4)/4\), from comparing the shuffle and stuffle products of \(\zeta(2)\) with itself.

## Finite derivative

For a fixed \(k\ge1\), take the dual WZ pair of the same lemma as polynomials in \(t\):
\[
 \bar F(t,k)=(-1)^k\binom{2k}{k}
 \left(\frac{(t+k+1)_{k-1}}{k!}\right)^4 q_1(t,k),\qquad
 \bar G(t,k)=(-1)^{k-1}k\binom{2k}{k}
 \binom{t+2k-1}{k-1}^{\!4}(3k+2t).
\]
Here \(q_1\) is the printed degree-six polynomial of the dual kernel, with
\(q_1(0,k)=k^4Q(k)\) and
\(\partial_t q_1(0,k)=k^3(64+384k+574k^2)\).
Set \(\bar F(t,0)=2(t+1)^2,\ \bar G(t,0)=0\).
The identity \(\bar F(t+1,k)-\bar F(t,k)=\bar G(t,k+1)-\bar G(t,k)\) holds for nonnegative integral \(t\) by the original pair, hence is a polynomial identity. This use of the polynomials imposes no zero convention at negative \(t\).

Differentiation at zero gives, for each \(k\ge1\),
\[
 4\bar F'(0,k)=(-1)^k\binom{2k}{k}^{5}
 \bigl(Q(k)(H_{2k}-H_k)+41k+16\bigr).
\]
Indeed the four product derivatives contribute \(4(H_{2k-1}-H_k)\). In the polynomial term
\((64+384k+574k^2)/k = 4(Q(k)/(2k)+41k+16)\),
which supplies the terminal reciprocal \(1/(2k)\). The same equality at \(k=0\) reads \(4\bar F'(0,0)=16\).

For a prime \(p>5\), put \(S(t)=\sum_{k=0}^{p-1}\bar F(t,k)\). The unweighted polynomial relation gives
\[
 S(t+1)-S(t)=p\binom{2p}{p}W(t),\qquad
 W(t)=(3p+2t)\prod_{j=1}^{p-1}\left(1+\frac{p+t}{j}\right)^4.
\]
Define the linear functional \(\mathcal B(t^i)=B_i\) with \(B_1=-1/2\). The Bernoulli difference and derivative rules imply \(S'(0)=p\binom{2p}{p}\mathcal B(W(t))\): for each monomial \(t^i\), the polynomial \((B_{i+1}(t)-B_{i+1}(0))/(i+1)\) is a discrete antiderivative with derivative \(B_i\) at zero. Bernoulli multiplication gives
\[
 S'(0)=\binom{2p}{p}\sum_{r=0}^{p-1}\mathcal B\bigl(W(pt+r)\bigr). \tag{1}
\]

## Evaluating the residue blocks

For \(p\ge11\) we may expand each \(W(pt+r)\) coefficientwise modulo \(p^6\) and apply \(\mathcal B\) at the same precision. Indeed its \(t^d\) coefficient is divisible by \(p^d\). For \(d\ge7\), \(v_p(B_d)\ge-1\) by von Staudt–Clausen (including the familiar \(B_0,B_1\) and odd indices). For \(d\le6\) the \(B_d\) are \(p\)-integral, and the low-degree polynomials used in the expansions below have degree at most five.

Write \(H_i=H_{p-1}^{(i)}\) within this section. Summing inverse powers in \(\mathbb F_p^\times\) gives \(H_i\equiv0\bmod p\) for \(1\le i\le5\). Reversal \(j\mapsto p-j\) gives \(2H_i\equiv-ipH_{i+1}\bmod p^2\) for odd \(i=1,3\), so both \(H_1,H_3\) vanish modulo \(p^2\). The same reversal to one further relevant order gives
\[
 2H_1\equiv-pH_2-p^2H_3-p^3H_4\equiv-pH_2\pmod{p^4}. \tag{2}
\]

For \(r=0\), expand \(\prod_{j=1}^{p-1}(1+p(1+t)/j)^4\) by the formal logarithm. Terms of the logarithm up through \(p^4\) are \(4p(1+t)H_1-2p^2(1+t)^2H_2+\tfrac43p^3(1+t)^3H_3-p^4(1+t)^4H_4\). The last two have coefficients divisible by \(p^5\), all logarithm terms shown have order at least three, and the additional factor \(p(3+2t)\) yields
\[
 W(pt)\equiv p(3+2t)\left[1+4p(1+t)H_1-2p^2(1+t)^2H_2\right]\pmod{p^6}.
\]
The three moments of \((3+2t)(1+t)^i\) for \(i=0,1,2\) are \(2,5/6,1/6\). Therefore the zero block in (1) is \(2p+\tfrac{10}{3}p^2H_1-\tfrac13p^3H_2\) modulo \(p^6\).

For a nonzero residue \(1\le r<p\), the numerator with \(j=p-r\) in the product defining \(W(pt+r)\) is \(p(t+2)\). The remaining factors at \(p(1+t)=0\), after dividing by \((p-1)!\), give \((1/r)\prod_{i=1}^{r-1}(1+p/i)\). Their reciprocal sum modulo \(p\) is \(-1/r\), since their residues run over the units other than \(r\). Thus
\[
 W(pt+r)\equiv
 p^4(t+2)^4\left(\frac{2}{r^3}
 +p\left(\frac{8H_{r-1}}{r^3}+\frac{3+2t-8(1+t)}{r^4}\right)\right)\pmod{p^6},
\]
where \(H_{r-1}\) has the original ordinary-harmonic meaning. These polynomials sum to zero modulo \(p^6\): the first and last coefficients contain \(H_3\) and \(H_4\), respectively, and \(\sum_{r=1}^{p-1}H_{r-1}/r^3=0\bmod p\). To see the latter, reversal of the two indices interchanges \(\sum_{a<r}a^{-1}r^{-3}\) and \(\sum_{a<r}a^{-3}r^{-1}\) with positive sign, while their sum is \(H_1H_3-H_4\).

Finally
\(\binom{2p}{p}\equiv2(1+pH_1-\tfrac12p^2H_2)\pmod{p^5}\)
by expanding \(\prod_{j=1}^{p-1}(1+p/j)\); as above the higher logarithmic terms and quadratic errors have adequate valuation. Substituting the zero block into (1) and using (2) gives
\[
 S'(0)\equiv4p+\tfrac{32}{3}p^2H_1-\tfrac83p^3H_2
 \equiv 4p+16p^2H_1\pmod{p^6}.
\]
Multiplying by four proves (128) for \(p\ge11\). For \(p=7\) the literal expression has seven rational summands. Reducing each in \(\mathbb Z/7^6\mathbb Z\) gives the residues listed below, whose sum and the original right side agree. Each unit denominator is taken after cancellation in the original term.

\[
16,\quad109473,\quad78141,\quad98201,\quad31213,\quad100842,\quad84035.
\]
Their sum is \(31325\bmod 117649\), also the residue of \(112+3136H_6\).

## Sources and exact scope

- [Sun original (127)–(128)](https://arxiv.org/html/2210.07238v9#S4). The related [author MathOverflow comment](https://mathoverflow.net/questions/436279/new-series-for-zeta5-involving-second-order-harmonic-numbers) prints the opposite real summand sign with the same RHS. The proof here uses the later printed article's sign.
- [Kh. and T. Hessami Pilehrood, EJC #P35 Lemma 1 and Theorem 6](https://emis.de/ft/29820#page=18). Both WZ carriers are inherited. The cited theorem has the unweighted finite polynomial and a different conclusion. The first-order deformations and the Bernoulli functional above are needed for the exact original claims.
- From #27149 and #27155, differentiation of the same finite rational identity precedes any modulus reduction. The change here is to evaluate a derivative of a polynomial discrete antiderivative, which allows Bernoulli multiplication to separate one zero block and \(p-1\) residue blocks without replacing the original \(p-1\) cutoff.
