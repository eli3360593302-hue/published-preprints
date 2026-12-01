# Sun C42, both original identities

[Research question card](../../../problems/arithmetic/sun-c42-both-original-identities-58d8ad83-c3e.md)

## Original problem

B_k=(4k)!/((k!)^4*48^(2k)); let W_k=(8k+1)(3H_(2k)-4H_k)+6. Infinite sum B_k W_k=16 sqrt(3) log(2)/pi. For every prime p>3, full k=0..p-1 sum B_k W_k=(p/3)(6+8p q_p(2)) modulo p^2.

All p>3, exact p-1 upper endpoint, order-one H, prime 3 Legendre symbol (p/3), q_p(2)=(2^(p-1)-1)/p. Real exact +6 term.

[C42 (121)–(122), Remark 42 (9); same in published chapter p.26](https://arxiv.org/html/2210.07238v9#S3)

## Result

Sun arXiv:2210.07238v9, Conjecture 42, equations (121) and (122) as printed, with the latter over every prime p>3 and the full cutoff p−1.

## Proof and verification

**Scope.** Sun arXiv:2210.07238v9, Conjecture 42, equations (121) and (122) as printed, with the latter over every prime p>3 and the full cutoff p−1.

Put \(m=(p-1)/2\), \(\chi=(p/3)=(-3/p)\), and write \(q_i=(i^{p-1}-1)/p\) when \(i=2,3\). Rising factorials are denoted by \((a)_n\). For nonnegative \(n,k\) set
\[
 R(n,k;x)=\frac{(1/2)_n(1/2+3x)_n(1/2)_{2n+3k}}
 {9^n27^k(1+3x)_{2n}(1)_{n+k}(1+x)_{n+k}(3/2-x)_k}.
\]
Let \(Q=(2n+3x)(2n+3x-1)\), and put
\[
 F(n,k;x)=\frac{4Q}{3(2x-1)}R(n,k;x),\qquad
 G(n,k;x)=\left(1+\frac{2k}{1-2x}\right)(6k+8n+6x+1)R(n,k;x).
\]
Then \(F(n+1,k)-F(n,k)=G(n,k+1)-G(n,k)\). For a direct certificate, divide by \(R(n,k;x)\), set \(u=2n+3k+1/2\), and use
\[
 \frac{R(n+1,k)}{R(n,k)}
 =\frac{(n+1/2)(n+1/2+3x)u(u+1)}
 {9(2n+3x+1)(2n+3x+2)(n+k+1)(n+k+x+1)},\qquad
 \frac{R(n,k+1)}{R(n,k)}
 =\frac{u(u+1)(u+2)}
 {27(n+k+1)(n+k+x+1)(k+3/2-x)}.
\]
Multiplying the relation by \(27(n+k+1)(n+k+x+1)(1-2x)\) and cancelling \(k+3/2-x\) in the \(G(n,k+1)\) term gives a polynomial identity by expansion. At \((0,0)\) the relation follows from the same identity, with \(Q=0\). This rational pair is the section of Au's Example VIII with \((a,b,c)=(-3x/2,x/2,0)\), using the analytic normalization shown here.

Write \(B_n=(4n)!/(48^{2n}(n!)^4)\) and \(T_n=B_n[(8n+1)(3H_{2n}-4H_n)+6]\). Duplication yields \(R(n,0;0)=B_n\) and \(\partial_xG(n,0;0)=T_n\). Indeed the logarithmic derivative of this \(R\) at zero is \(3(2H_{2n}-H_n)-3H_{2n}-H_n\). The finite rectangle reads
\[
 \sum_{n=0}^{N-1}G(n,0;x)
 =\sum_{n=0}^{N-1}G(n,K;x)+\sum_{k=0}^{K-1}\{F(0,k;x)-F(N,k;x)\}.
 \tag{1}
\]

## The real sum

For \(x\) real and sufficiently small, let \(D_n(x)=(1/2)_n(1/2+3x)_n/(1+3x)_{2n}\), and
\[
 C(x)=\frac{6\Gamma(1+x)\Gamma(3/2-x)}{\pi^{3/2}(1-2x)}.
\]
Triplication of the \(2n+3k\) factor and the fixed-\(n\) gamma-ratio asymptotic give \(\lim_{k\to\infty}G(n,k;x)=C(x)D_n(x)\). Here is a uniform bound that permits passage to the infinite rectangle. Apart from the prefactor \(\Gamma(1+x)\Gamma(3/2-x)D_n(x)/(2\pi^{3/2})\), the triplicated \(R\) is
\[
 M(n,k;x)=\frac{\Gamma(k+2n/3+1/6)\Gamma(k+2n/3+1/2)\Gamma(k+2n/3+5/6)}
 {\Gamma(k+n+1)\Gamma(k+n+1+x)\Gamma(k+3/2-x)}.
\]
For \(n\ge1\), the triple \(k+n+1/2,\ k+n+1/2,\ k+1/2\) majorizes the numerator triple. Thus log convexity bounds the numerator by the corresponding product. The gamma-ratio bounds then give
\[
 M(n,k;x)\ll (k+n+1)^{-1-x}(k+1)^{-1+x}\ll(k+1)^{-2}
\]
uniformly for \(|x|\le1/10\). For \(n=0\) the same last bound follows from the three fixed-shift gamma ratios. Also \(D_n(x)\ll 4^{-n}(n+1)^c\) for a fixed \(c\), by duplication and gamma ratios. Therefore the top row sum of \(F(N,k;x)\) tends to zero uniformly as \(N\to\infty\), while the sums of \(G(n,K;x)\) have an exponentially summable upper bound in \(n\), uniform in \(K\). Equation (1) gives
\[
 \sum_{n\ge0}G(n,0;x)=C(x)\sum_{n\ge0}D_n(x)+\sum_{k\ge0}F(0,k;x). \tag{2}
\]
The first two series may be differentiated at zero by their exponential bounds and the logarithmic derivative bounds on the rising factorials. For the last series, divide by \(x\) using \(F(0,k;0)=0\), then use the uniform \((k+1)^{-2}\) bound to take the limit of the quotient.

At zero, \(D_n=(1/2)_n4^{-n}/n!\) and \(D_n'=3D_n(H_{2n}-H_n)\). Also \(C(0)=3/\pi\) and \(C'(0)/C(0)=2\log2\) by the digamma recurrence and duplication. For \(0\le z<1\), put \(s=\sqrt{1-z}\). Differentiating the binomial generating function in its exponent gives \(\sum (1/2)_n(2H_{2n}-H_n)z^n/n!=-\log(1-z)/s\). The integral for \(H_n\) gives \(\sum (1/2)_nH_n z^n/n!=2\log[(1+s)/(2s)]/s\): substitute \(u=\sqrt{1-zt}\) into \(\int_0^1[(1-z)^{-1/2}-(1-zt)^{-1/2}]\,dt/(1-t)\). Thus the generating function for \(H_{2n}-H_n\) with these binomial coefficients is \(\log[2/(1+s)]/s\). At \(z=1/4\) this gives the first contribution in (2) as
\[
 \frac{2\sqrt3}{\pi}\left(2\log2+3\log\frac4{2+\sqrt3}\right).
\]
For the second contribution, \(\partial_xF(0,k;0)=4A_k\) with
\[
 A_k=\frac{(1/2)_{3k}}{27^k(k!)^2(3/2)_k}
     =\frac{(1/6)_k(5/6)_k}{(k!)^2(2k+1)} .
\]
The beta integral for \((1/2)_k/k!\) gives
\[
 \sum_{k\ge0}A_k=\frac2\pi\int_0^{\pi/2}
 {}_2F_1(1/6,5/6;3/2;\sin^2\theta)\,d\theta
 =\frac3\pi\int_0^{\pi/2}\frac{\sin(2\theta/3)}{\sin\theta}\,d\theta
 =\frac{3\sqrt3}{2\pi}\log(2+\sqrt3).
\]
The second equality is the elementary trigonometric hypergeometric formula (DLMF 15.4.16, or by substitution into the Gauss equation and normalization at zero). Interchange for the beta integral follows by monotone convergence. The last equality uses \(t=\theta/3\), \(\sin(2t)/\sin(3t)=2\cos t/(3-4\sin^2t)\), then \(u=\sin t\). Addition gives \(16\sqrt3\log(2)/\pi\).

## The full finite sum

Fix any prime \(p>3\). Take \(N=m+1,K=m\) in (1) and differentiate at zero as an identity of rationals. Write \(R_0=R(n,k;0)\) and
\[
 D=3\sum_{i=0}^{n-1}(1/2+i)^{-1}-3H_{2n}-H_{n+k}
     +\sum_{i=0}^{k-1}(3/2+i)^{-1};
\]
then \(R'=R_0D\). At \(n=m+1,\ k<m\) the two \((1/2)_n\) factors together supply two \(p\)'s, and \((1/2)_{2n+3k}\) supplies at least one. The \((2n)!\) denominator has exactly one \(p\); both \((n+k)!\) factors and \((3/2)_k\) are units. Thus \(v_p(R_0)\ge2\). Since \(Q(n,0)=p(p+1)\) and \(v_p(D)\ge-1\) on this row, \(F'(m+1,k;0)\equiv0\bmod p^2\).

At \(k=m,\ 1\le n\le m\), \((1/2)_{2n+3m}\) contains the factors \(p/2,3p/2\), and the sole denominator nonunit is \(p/2\) from \((3/2)_m\). Thus \(v_p(R_0)\ge1\), and \(D-2/p\) is integral. On this column the derivative of \(G\) is
\[
 R_0\{(3p+8n-2)(pD+4m)+6p\}.
\]
Here \(pD+4m\equiv2+4m=2p\equiv0\bmod p\), so this derivative vanishes modulo \(p^2\). The same expression at \(n=0\) uses \(R_0=A_m,\ D=2H_p-2H_m-2\) and gives \(G'(0,m;0)\equiv pA_m(6+4H_m)\bmod p^2\), since \(H_{p-1}\equiv0\bmod p\). Consequently
\[
 \sum_{n=0}^m T_n\equiv4\sum_{k=0}^{m}A_k-4A_m+pA_m(6+4H_m)\pmod{p^2}.
 \tag{3}
\]

By Mao–Sun, Theorem 1.2, (1.5) of arXiv:1601.04782v1, the sum of the \(A_k\) through \(m\) is congruent to \(\chi(3^p+1)/4\). Both the cutoff and the factor \(2k+1\) are as in that theorem. For the endpoint,
\[
 A_m=\frac{(1+p/2)_{p-2}}{2\,27^m(m!)^2}
 \equiv -\frac{\chi}{2}\left(1+p\left(\frac32+2q_2-\frac32q_3\right)\right)\pmod{p^2}.
\]
Indeed \(H_{p-2}\equiv1\), \((p-2)!/(m!)^2=\binom{p-1}{m}/(p-1)\), \(\binom{p-1}{m}\equiv(-1)^m(1-pH_m)\), and \(27^m\equiv (3/p)(1+\tfrac32 p q_3)\). Euler's criterion fixes the sign of the latter square root and \((-1)^m(3/p)=\chi\). The relation \(H_m\equiv-2q_2\bmod p\) follows by expanding \(\binom{p}{j}/p\equiv(-1)^{j-1}/j\bmod p\) in \(2^p-2\) and pairing reciprocal residues. Equation (3) is now \(\sum_{n=0}^m T_n\equiv\chi(6+8pq_2)\).

For \(m<n<p\), \(v_p(B_n)=\lfloor4n/p\rfloor\ge2\). The only nonunit term in \(H_{2n}\) comes from \(1/p\); \(H_n\) is integral. Hence
\[
 \sum_{n=m+1}^{p-1}T_n\equiv \frac3p\sum_{n=m+1}^{p-1}(8n+1)B_n\pmod{p^2}.
\]
The last unweighted sum is \(0\bmod p^3\), by taking the difference of Guo–Zudilin's (2) and (3) in arXiv:1803.01830 (Theorem 1.1 at \(q=1,n=p\)); both congruences hold for every \(p>3\). This pays for the original full cutoff.

## Source and reuse record

- [Sun exact original (121) and (122)](https://arxiv.org/html/2210.07238v9#S3), also published CANT VI p.26.
- [Au v4 Example VIII and Seed10](https://arxiv.org/html/2602.08721v4). The paper gives the three-parameter WZ carrier. Its displayed tentative first identity has \(6(8n+1)\) in place of the original constant \(6\) after multiplying by six, and also prints a different RHS under that normalization. Its second and third displayed identities concern other harmonic directions. The infinite boundary above explicitly includes the persisting \(G(n,K)\) limit.
- [Mao–Sun Theorem 1.2 (1.5)](https://arxiv.org/abs/1601.04782) evaluates the different half-truncated \(A_k\) carrier. [Guo–Zudilin (2)–(3)](https://arxiv.org/pdf/1803.01830#page=2) cover the exact unweighted overlap used to remove the upper harmonic tail.
- Actual transfer from #27119 v4350: use one shifted rational WZ pair and differentiate the finite rectangle before taking residues, keeping every harmonic denominator with \(p\)-adic loss. Here the half-width choice makes both shifted edges vanish except the \(n=0,k=m\) endpoint. The nonzero real boundary, Mao–Sun edge and Guo–Zudilin transfer pay for the different \(1/9\) carrier. The GitHub/Lean and primary exact-result checks at intake found no proof of these two original weighted formulas.
