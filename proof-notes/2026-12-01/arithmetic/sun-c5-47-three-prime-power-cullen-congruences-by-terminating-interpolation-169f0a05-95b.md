# Sun C5.47: three prime-power Cullen congruences by terminating interpolation

[Research question card](../../../problems/arithmetic/sun-c5-47-three-prime-power-cullen-congruences-by-terminating-interpolation-169f0a05-95b.md)

## Original problem

Let H_n^(m)=sum_{j=1}^n j^(-m) for integers n>=0 and m>=2, with H_0^(m)=0, let B_n denote the nth Bernoulli number, and set R(k)=43680k^4+20632k^3+4340k^2+466k+21. Prove that sum_{k=0}^infinity binom(2k,k)^8 binom(4k,2k)/2^(32k)(17H_(2k)^(4)-H_k^(4))+(1796k+193)/(2k+1))=8704/45; that sum_{k=0}^infinity binom(2k,k)^8 binom(4k,2k)/2^(32k)(127H_(2k)^(6)-2H_k^(6))+1323(4k+1)/(2k+1)^3)=126976 pi^2/945; and that sum_{k=0}^infinity binom(2k,k)^8 binom(4k,2k)/2^(32k)(4354H_(2k)^(8)-17H_k^(8))-4182(4k+1)/(2k+1)^5)=-197632 pi^4/4725. Also prove that, for every prime p>3, the first corresponding finite sum from k=1 to (p-1)/2 is congruent to (51/10)p^5 B_(p-5) modulo p^6; and, for every prime p>5, the second and third corresponding finite sums from k=0 to (p-3)/2 are congruent respectively to (6144/5)p^3 B_(p-5) modulo p^4 and -(12288/5)p B_(p-5) modulo p^2.

B_n Bernoulli numbers; note the first sum starts at k=1 (as printed in v10).

[Section 5, Conjecture 5.47 (ii)](https://arxiv.org/abs/2307.03086v10)

## Result

Sun C5.47: three prime-power Cullen congruences by terminating interpolation.

All three congruences of Sun arXiv:2307.03086v10 C5.47(ii), at the printed cutoffs, valuations and prime restrictions. The separate three real series of C5.47(i) are exactly (C4), (C6), (C8) of Shalev, arXiv:2610.04770v1, Theorem 5.1.

## Proof and verification

**Scope.** All three congruences of Sun arXiv:2307.03086v10 C5.47(ii), at the printed cutoffs, valuations and prime restrictions. The separate three real series of C5.47(i) are exactly (C4), (C6), (C8) of Shalev, arXiv:2610.04770v1, Theorem 5.1.

For positive integer \(r\) let \(H_n^{(r)}=\sum_{j=1}^n j^{-r}\), \(H_0^{(r)}=0\), and put
\[
 w_n=\frac{\binom{2n}{n}^{8}\binom{4n}{2n}}{2^{32n}}
 =\frac{(1/2)_n^7(1/4)_n(3/4)_n}{(n!)^9\,4096^n},\quad
 R_n=43680n^4+20632n^3+4340n^2+466n+21 .
\]
To prove the arithmetic part, set \(h=(p-1)/2\). Denote the three summands in order by \(t_{4,n},t_{6,n},t_{8,n}\), including \(w_n\). Thus their rational corrections inside \(w_n\) are \((1796n+193)/(2n+1)\), \(1323(4n+1)/(2n+1)^3\), and \(-4182(4n+1)/(2n+1)^5\). We show
\[
 \sum_{n=1}^{h}t_{4,n}\equiv\tfrac{51}{10}p^5B_{p-5}\pmod {p^6},\quad
 \sum_{n=0}^{h-1}t_{6,n}\equiv\tfrac{6144}{5}p^3B_{p-5}\pmod {p^4},\quad
 \sum_{n=0}^{h-1}t_{8,n}\equiv-\tfrac{12288}{5}pB_{p-5}\pmod {p^2}.
\]
The first takes \(p>3\), the latter two \(p>5\). We assume \(p\ge7\) until the explicit final calculation at 5.

## 1. The finite parameter coefficients and the stopping identity

Let \(e_r\) be the \(r\)-th elementary symmetric function of \(\varphi_1^2,\ldots,\varphi_4^2\), and write
\[
 T_n(\varphi)=w_n P(n;\varphi)\,
 \frac{\prod_{u=1,3,\ldots,2n-1}\prod_{\epsilon=(1,\pm1,\pm1,\pm1)}
       (1-\langle\epsilon,\varphi\rangle^2/u^2)}
      {\prod_{j=1}^{2n+1}\prod_{i=1}^4(1-\varphi_i^2/j^2)}.
\]
Here \(P=\mathcal P_{\mathrm C}\) of [Shalev, (32), Table 3 and (14)](https://arxiv.org/html/2610.04770v1#A1). Let \(C_j=[e_j]\sum_{n<h}T_n\) for \(j=2,3,4\), \(C_{22}=[e_2^2]\sum_{n<h}T_n\), and \(C_0=\sum_{n<h} w_nR_n\). The finite sum has a well-defined power series in the \(e_r\) with coefficients in \(\mathbf Z_p\) since every \(2n+1\) and \(j\) is a \(p\)-unit. To see no divisions by permutation-group orders are needed, expand first in \(\varphi\) by total degree. Each component is an even symmetric polynomial, and the fundamental theorem for symmetric polynomials over \(\mathbf Z_p\) expresses it in the elementary symmetric functions.

In the quartic, sextic and octic directions of [Shalev, (18), (7), (15)](https://arxiv.org/html/2610.04770v1#S4), the only nonzero elementary symmetric function is respectively \(e_2=-x^4,e_3=x^6,e_4=-x^8\). If an odd-index sum is denoted by \(O_r(n)=\sum_{u=1,3,\dots,2n-1}u^{-r}=H_{2n}^{(r)}-2^{-r}H_n^{(r)}\), the respective product contributions at first order in \(x^r\) are \(16O_4(n)+H_{2n+1}^{(4)}\), \(-128O_6(n)+H_{2n+1}^{(6)}\), and \(2176O_8(n)+H_{2n+1}^{(8)}\). Let \(P_j(n)=P_{\mathrm C,j}(n)\) from (14). The three polynomial contributions are \(-4P_2(n)/(2n+1)^4\), \(-64P_3(n)/(2n+1)^6\), \(-64P_4(n)/(2n+1)^8\). Inserting the printed polynomials gives
\[
\begin{split}
 R_n-4P_2(n)&=(1796n+193)(2n+1)^3,\\
 R_n-64P_3(n)&=-1323(4n+1)(2n+1)^3,\\
 R_n-64P_4(n)&=-2091(4n+1)(2n+1)^3.
\end{split}
\]
Accordingly, the three relevant sums up to \(h-1\) are \(-C_2,-C_3,-2C_4\), respectively. Also \(t_{4,0}=193\).

Use (11) of Shalev. If \(\sum_i\varphi_i=p\), then \(\tau_1=p/2\), since \(\theta\mapsto\varphi\) in (9) preserves the sum of the four coordinates. The numerator of \(T_n\) has the factor \(1-p^2/p^2\) for every \(n>h\), so the series terminates. For the choices below each \(\varphi_i\) is either zero or is not an integer. The cosine product \(E\) of (9)–(11) vanishes because \(\cos(\pi p/2)=0\); Lemma 2.1 gives \(V=\prod_i\sin(\pi\varphi_i)\). Thus (11) yields the exact algebraic identity
\[
 \sum_{n=0}^{h}T_n(\varphi)=1024\prod_i\varphi_i.                 \tag{1}
\]
If some \(\varphi_i=0\), the same evaluation applies with \(\operatorname{sinc}0=1\) and both sides of the trigonometric expression zero. This step transfers the real parametric parent only at terminating parameters, before doing any \(p\)-adic expansion.

## 2. Four stopping parameters and the prime-square coefficient

Write \(\lambda=(1-i)/2\). For
\[
 v=0,\quad 1,\quad v_\pm=1\pm1/\sqrt2
\]
take \(\varphi=p(a,ia,b,ib)\) where \(a+b=\lambda,\ ab=\lambda^2v\). The coordinates sum to \(p\). At \(v=0\) choose \(b=0\); the two nonzero coordinates are nonreal. For the other three real values \(v>1/4\) and \(v\ne 1/2\); \(a,b=\lambda(1\pm i\sqrt{4v-1})/2\) each have nonzero real and imaginary parts, as do \(ia,ib\). They therefore satisfy the hypothesis for (1). All are algebraic and \(p\)-integral after removing \(p\), since only powers of 2 appear in the denominators of the square-root expressions. The invariant coordinates and the right side of (1) are
\[
 e_1=e_3=0,\quad e_2=p^4c,\quad e_4=p^8d,\quad
 c=(1-4v+2v^2)/4,\quad d=v^4/16,\quad 1024\prod_i\varphi_i=256p^4v^2.
\]
These follow from \(\lambda^2=-i/2\) and \(\lambda^4=-1/4\). In particular \(c(v_\pm)=0\).

Put \(W=w_h\), \(F_r=H_{p-1}^{(r)}\), \(J_r=H_h^{(r)}\), and \(A_4=17F_4-J_4\). The valuation of \(W\) is one by the factorial formula. The factor of the denominator of \(T_h\) at \(j=p\) is \(1+c+d\); keep it exact. Under the present restriction, (32) and Table 3 give after division by this factor
\[
\begin{split}
 K(v,p)&=\frac{R_h+4cP_2(h)+64dP_4(h)
 +16c^2p^3(28h+23)-64c^3p^3(4h+1)+256cdp^3(8h+3)}{1+c+d}\\
 &=1024-5120p+9728p^2-512(v+16)p^3+256(v^2+2v+10)p^4.       \tag{2}
\end{split}
\]
This simplification is a rational identity: substitute \(h=(p-1)/2,c=(1-4v+2v^2)/4,d=v^4/16\) and multiply through by \(1+c+d=(v^2-2v+2)(v^2+2v+10)/16\). In particular the denominator is nonzero at all four real \(v\), and its cancellation takes place over characteristic zero before any reduction, including at primes where that factor is a nonunit.

For the other factors of \(T_h\), the numerator product at an odd \(u<p\) starts \(1-16c p^4/u^4\) and has homogeneous corrections of degrees 8 and higher. Indeed it is symmetric in the parameter squares and on the quartic direction (18) its degree-four part is \(16x^4/u^4\) with \(e_2=-x^4\). Degree eight has a coefficient independent of \(u\) times \(u^{-8}\). The denominator at \(1\le j<p\) is \(1+c p^4/j^4+d p^8/j^8\). Taking the formal logarithm to degree eight gives degree four \(-cp^4(16O_4(h)+F_4)=-cp^4 A_4\). Its degree eight is a linear combination of \(p^8O_8(h)\) and \(p^8F_8\), with \(p\)-integral coefficients, and vanishes mod \(p^9\). In fact \(F_8,J_8\equiv0\bmod p\) for \(p\ge7\): the full inverse-power sum vanishes by the cyclic multiplicative group (since \(p-1\nmid8\)), and for even order the half sum is half the full sum mod \(p\). The same holds for order four, so \(A_4\in p\mathbf Z_p\) and the square of the degree-four logarithm is zero mod \(p^9\). Multiplying by \(WK\) gives
\[
 T_h(\varphi)\equiv W K(v,p)(1-cp^4A_4)\pmod {p^{10}}.          \tag{3}
\]
All arguments are over the relevant ring of algebraic \(p\)-integers; extracted rational congruences therefore use the original \(p\)-adic valuation.

Using (1)–(3) and the invariant expansion of the indices \(n<h\) gives
\[
 C_0+p^4 cC_2+p^8c^2C_{22}+p^8dC_4
 \equiv \alpha+\beta v+\gamma v^2 + W K(v,p)c p^4 A_4
 \pmod {p^{10}},                                               \tag{4}
\]
where \(\alpha+\beta v+\gamma v^2=256p^4v^2-WK(v,p)\). In particular
\[
 \beta=512p^3(1-p)W,\qquad \gamma=256p^4(1-W).
\]
At the two roots \(v_\pm\), one has \(v^2=2v-1/2\) and \(d=3v/8-7/64\). Their difference \(v_+-v_-=\sqrt2\) is a \(p\)-unit. Subtracting the two congruences and then inserting the result in either one yields, with \(\delta=p+(1-2p)W\),
\[
 p^8 C_4\equiv\tfrac83(\beta+2\gamma)=\tfrac{4096}{3}p^3\delta,\qquad
 C_0\equiv \alpha+\tfrac7{24}\beta+\tfrac1{12}\gamma
 \pmod {p^{10}}.                                               \tag{5}
\]

## 3. The sextic coefficient

Specialize \(\varphi=(0,x,\omega x,\omega^2 x)\), \(x=p/2,\ \omega^3=1,\ \omega\ne1\). The sum of the coordinates is zero here, but the signed form \(x-\omega x-\omega^2x=p\) occurs up to sign in the numerator. The terminating series therefore stops at \(h\). Its exact value is zero by (7) of Shalev, since \(\cot\pi x=0\) and the other cotangents are finite. The denominator at \(j=p\) is \(1-1/64\); keep it exact and divide before reducing. Formula (32) gives
\[
 K_6=\frac{64}{63}(R_h-P_3(h))
     =1024-5120p+9728p^2-8320p^3+2688p^4.                     \tag{6}
\]
For \(r\) even, compare the two pairings of the units \(1,\ldots,p-1\), first \(j,p-j\) and then \(2j,p-2j\), \(j=1,\ldots,h\). Expanding the denominators to second order gives
\[
 \begin{split}
 F_r&\equiv 2J_r+rpJ_{r+1}+\tfrac{r(r+1)}2p^2J_{r+2},\\
 2^r F_r&\equiv 2J_r+\tfrac r2pJ_{r+1}+\tfrac{r(r+1)}8p^2J_{r+2}
 \end{split}\pmod{p^3}.
\]
Hence \(A_6=127F_6-2J_6\equiv0\bmod p^3\) (the remaining term involves \(p^2J_8\)). The numerator at odd \(u<p\) is \((1-p^6/u^6)^2\) by (7), and the denominator away from \(j=p\) is \(1-p^6/(64j^6)\). Their ratio is \(1-(p^6/64)A_6\bmod p^{12}\). As \(W\) has valuation one, the \(A_6\) term vanishes modulo \(p^{10}\). The normalized identity hence gives \(C_0+(p^6/64)C_3+WK_6\equiv0\bmod p^{10}\). Inserting (5) and (6) and expanding the polynomial of (2) gives
\[
 C_0+WK_6\equiv \tfrac{64}{3}p^3\delta \pmod {p^{10}},\qquad
 -C_3\equiv \tfrac{4096}{3}\frac{\delta}{p^3}\pmod {p^4}.       \tag{7}
\]

## 4. The quartic coefficient with its original two endpoints

Subtract (4) at \(v=1\) from (4) at \(v=0\). The values of \(c\) are \(-1/4,+1/4\) at \(v=1,0\), respectively, so \(c^2\) is the same in both and its unknown coefficient cancels. Also \(d=1/16,0\) at \(v=1,0\). Thus
\[
 -C_2\equiv \frac{2(\beta+\gamma)}{p^4}-\frac{p^4C_4}{8}
    -\frac{W A_4}{2}\bigl(K(0,p)+K(1,p)\bigr)\pmod {p^6}.
\]
Here the original sum is \(-C_2-193+t_{4,h}\), with
\(t_{4,h}= W(R_h A_4+(898p-705)/p)\).
Inserting (5) for \(p^4 C_4\), the nonharmonic terms combine to \(445\delta/(3p)\), and
\(R_h-\tfrac12(K(0,p)+K(1,p))=-107p^3(2p-1)\).
These are polynomial identities after multiplying through by \(p\). Consequently
\[
 \sum_{n=1}^h t_{4,n}
 \equiv \frac{445\,\delta}{3p} -107p^3(2p-1)W A_4\pmod {p^6}. \tag{8}
\]

## 5. The common binomial factor and the Bernoulli evaluations

The exact factorial identity at the midpoint is
\[
 P_p:=\frac{(2p-1)W}{p}
 =\left(\frac{(-1)^h\binom{p-1}{h}}{4^{p-1}}\right)^8
  \frac12\binom{2p}{p}.
\]
Write \(U=(-1)^h\binom{p-1}{h}=\prod_{j=1}^h(1-p/j)\). The identity
\(\prod_{j=1}^h(1-p/(2j))=U/2^{p-1}\) follows by taking the product of the odd numbers \(p-2j\). Thus
\(U/4^{p-1}=\prod_{j=1}^h(1-p/(2j))^2/(1-p/j)\).
Also \(\binom{2p}{p}/2=\prod_{j=1}^{p-1}(1+p/j)\). Pairing \(j\) with \(p-j\) writes each paired factor as \((1+y)(1-2y)/(1-y)\), \(y=p/j\). In \(\log P_p\), the coefficient of \(p^rJ_r/r\) is therefore
\[
 8(1-2^{1-r})+(-1)^{r-1}-2^r+1.
\]
It is zero for \(r=1,2,3\), equals \(-9\) for \(r=4\), and equals \(-45/2\) for \(r=5\). Terms \(r\ge6\) vanish modulo \(p^6\) for \(p\ge7\) since \(r-v_p(r)\ge6\). The first pairing formula above at \(r=4\) gives \(F_4\equiv2J_4+4pJ_5\bmod p^2\). Thus
\[
 \log P_p\equiv-\tfrac98p^4 F_4
 \equiv -\tfrac9{10}p^5B_{p-5}\pmod {p^6}.
\]
The last step is the classical Glaisher–Lehmer even-order congruence \(H_{p-1}^{(4)}\equiv(4/5)p B_{p-5}\bmod p^2\) ([Hessami Pilehroods and Tauraso, Introduction](https://arxiv.org/pdf/1206.0407v3#page=2)), applicable for \(p\ge7\). Exponentiation gives the same leading term for \(P_p-1\). In particular
\[
 \delta=p(1-P_p)\equiv\tfrac9{10}p^6B_{p-5}\pmod {p^7}.
\]
The two pairings for \(r=4\) taken mod \(p^2\) also give \(2J_4\equiv31F_4\bmod p^2\), so \(A_4\equiv(3/2)F_4\equiv(6/5)pB_{p-5}\bmod p^2\).

Now \(-2C_4\equiv-(8192/3)\delta/p^5=-(12288/5)pB_{p-5}\bmod p^2\) by (5). Formula (7) gives \((6144/5)p^3B_{p-5}\bmod p^4\). In (8), \((2p-1)W=p-\delta\). Its two terms are \((1335/10)p^5B_{p-5}\) and \(-(642/5)p^5B_{p-5}\) modulo \(p^6\), giving the required \(51/10\).

Finally, \(p=5\) is required only in the first congruence. Direct substitution at \(n=1,2\) gives \(56656665/2^{27}\) and \(896068262391435/2^{63}\). Their residues modulo \(5^6\) are 9555 and 14195, with sum 8125 modulo \(5^6\). This equals \((51/10)5^5 B_0\) modulo \(5^6\). All three arithmetic conclusions and the three known real conclusions thus cover the original C5.47.
