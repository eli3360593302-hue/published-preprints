# Sun C5.5: two Chu–Zhang coefficients and the reflected boundary congruences

[Research question card](../../../problems/arithmetic/sun-c5-5-two-chu-zhang-coefficients-and-the-reflected-boundary-congruences-11a4aed9-1e1.md)

## Original problem

Let H_n^(m)=sum_{j=1}^n 1/j^m for n≥0 and m=2,3, with H_0^(m)=0. Let B_n be the Bernoulli numbers defined by t/(e^t−1)=sum_{n=0}^∞ B_n t^n/n!. Can one prove both series identities
sum_{k=1}^∞ [(-16)^k ((5k−1)H_{k−1}^(2)−4(4k−1)/(2k−1)^2)]/[(2k−1)k² binom(2k,k) binom(4k,2k)] = π⁴/6,
sum_{k=1}^∞ [(-16)^k ((5k−1)H_{k−1}^(3)+12(4k−1)/(2k−1)^3)]/[(2k−1)k² binom(2k,k) binom(4k,2k)] = −4π²ζ(3),
and, for every odd prime p, both congruences
sum_{k=0}^{(p−3)/2} [binom(2k,k) binom(4k,2k)/((2k+1)(−16)^k)] ((5k+1)H_k^(2)+4(4k+1)/(2k+1)^2) ≡ −(p/6)B_{p−3} (mod p²),
sum_{k=0}^{(p−3)/2} [binom(2k,k) binom(4k,2k)/((2k+1)(−16)^k)] ((5k+1)H_k^(3)−12(4k+1)/(2k+1)^3) ≡ −6B_{p−3} (mod p)?

H_n^{(m)} generalized harmonic numbers, H_0=0; congruences in the p-adic rationals.

[Section 5, Conjecture 5.5](https://arxiv.org/abs/2307.03086)

## Result

For the odd terms in (H), $D_l=-2\sum_{i>v_l,\ i\text{ even}}i^{-1}$ and $H_l^{(2)}=-4\sum_{i>v_l,\ i\text{ even}}i^{-2}$. Denote increasing-index harmonic sums over prescribed parities by $M(\text{parities};\text{exponents})$ with $O,E$ for odd, even. Collecting the odd terms and the endpoint constants just evaluated gives

$$
[t]L=-64 M(OEE;111)-48M(OE;12)-16M(OE;21)-4M(O;3)-\tfrac34J.
$$

The respective $M$'s are $-3b/16,\ 7b/16,\ -7b/16,\ b/4$. To check, insert $(1\pm(-1)^j)/2$ at each index and use [Tauraso, Corollaries 2.4–2.5 and Theorem 2.1](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v17i1r16/pdf#page=6). In signed-index notation, the depth-two odd-even sum is $\tfrac14(H(1,2)+H(1,-2)-H(-1,2)-H(-1,-2))=7b/16$; reversing both indices gives the other. In the depth-three case, the unsigned $H(1,1,1)=0$, the outer single-sign terms cancel, and $8M(OEE;111)=H(1,-1,1)-2H(-1,-1,1)-H(-1,-1,-1)$. The three Fermat-quotient terms cancel, leaving $-3b/2$. The singleton odd cube follows by reflection of the even cube. This proves $[t]L=-3b/2$ and (F) equals $5pb/2$.

## Proof and verification

## Full real branches by directly specializing the published Chu–Zhang parent

At \(A=a+2n, B=b,C=c+n,D=d+n,E=e+n\) define \(H_n(j)=(A+2j)(B)_j(C)_j(D)_j(E)_j/[(1+A-B)_j(1+A-C)_j(1+A-D)_j(1+A-E)_j]\). Put \(L=1+A-B\), \(X=1+2A-B-C-D-E\), \(V(j)=(C+j)(D+j)(E+j)\), and
\[
r_n=-\frac{CDE(L-C)(L-D)(L-E)}{L(L+1)(1+A-C)(1+A-D)(1+A-E)X},\qquad
s_n(j)=-1-\frac{V(j)}{(A+2j)(L+j)X}.
\]
Direct division by \(H_n(j)\) and multiplying by \((A+2j)(L+j)(L+j+1)\prod_{u=C,D,E}(1+A-u+j)\) gives the polynomial identity for \(H_n(j)-r_nH_{n+1}(j)=\Delta_j(s_n(j)H_n(j))\). The cubic numerator of \(s_n\) is \(-[(A+2j)(L+j)X+V(j)]/X\) and the scalar multiplier of \((A+2j+2)V(j)\) after clearing the ratios is \(-(L-C)(L-D)(L-E)/X\). This is the Chu–Zhang Lemma 7 / Theorem 9 recurrence, also described in [Campbell, arXiv:2502.15249](https://arxiv.org/abs/2502.15249). For \(\Re X>0\), \(s_n(j)H_n(j)=O(j^{-2\Re X})\), so \(\Omega_n=\sum_j H_n(j)\) satisfies \(\Omega_n=A+CDE/(LX)+r_n\Omega_{n+1}\).

Take \((a,b,c,d,e)=(1+2t,1/2+2t,1/2+t,1/2+t,1+2t)\). Here \(L=2n+3/2,\ X=n+1/2-2t\), \(L-C=L-D=n+1-t,\ L-E=X\). Thus \(U_n=\prod_{i=0}^{n-1}r_i\) is
\[
 U_n=\frac{(-1)^n(1+2t)_n(1-t)_n^2}{(1)_n(3/2)_{2n}}
       \left(\frac{1/2+t}{n+1/2+t}\right)^2.
\]
The iterated remainder \(U_n\Omega_n\to0\) for real small \(t\): \(r_n\to -1/4\); \(C,D\) divided by their lower shifted-factorial ratios cost at most 1, the \(E\) ratio costs \(O((1+j)^{2|t|})\), and for \(n\ge2\) the \(B\) ratio is bounded by \((B)_j/(11/2)_j\). These give \(\Omega_n=O(n+1)\). Local normal convergence follows for the accelerated series by its term ratio.

Set \(k=n+1,\ m=k-1/2,\ b_k=(-16)^k/[(2k-1)k^2\binom{2k}k\binom{4k}{2k}]\), and \(Z_r=(1+2t)_r(1-t)_r^2/(r!)^3\). Multiplication of \(\Omega_0\) by \(-4/(1+2t)^2\) gives
\[
 \sum_{k\ge1}b_k Z_{k-1}(t) Q(k-1/2,t)
 =-\frac{\Gamma(3/2)\Gamma(1/2+t)^2\Gamma(1/2-2t)}
 {\Gamma(1+2t)\Gamma(1-t)^2},\qquad
 Q(m,t)=m\left[\frac{4m+1}{m+t}+\frac{m+1/2+2t}{m-2t}\right].
\]
The right evaluation uses classical Dougall \( {}_5F_4 \) at \(e=a\), and \(\Gamma(3/2+t)=(1/2+t)\Gamma(1/2+t)\). The coefficients of \(Q\) at orders 0,1,2,3 are \(5m+3/2,0,3(4m+1)/m^2,3(4m+1)/m^3\), respectively. The \(Z\) coefficients at orders 1,2,3 are \(0,-3H_{k-1}^{(2)},2H_{k-1}^{(3)}\). On the right the value at zero is \(-\pi^2/2\), the log coefficient at order one is zero, at order two \(\pi^2\) and at order three \(16\zeta(3)\). Multiplying the second coefficient by \(-1/3\) and the third by \(1/2\) gives original (5.8) and (5.9), with all indices. Attribution: these two real results are direct coefficient consequences of the published Chu–Zhang acceleration plus classical summation; include precise substitution and identities.

## The arithmetic kernel by reflection

In the last identity the summand's meromorphic continuation in \(k\) has factor
\[
 b_k Z_{k-1}(t)=
 \frac{e^{\pi i k}\Gamma(1/2)\Gamma(k+2t)\Gamma(k-t)^2}
 {(2k-1)\Gamma(1/2+2k)\Gamma(1+2t)\Gamma(1-t)^2\Gamma(k)} .
\]
For \(k=-n+\epsilon,\ n\ge0\), it vanishes to first order in \(\epsilon\) for generic \(t\); reflection gives
\[
[\epsilon] (b_{-n+\epsilon}Z_{-n-1+\epsilon}Q(-n-1/2+\epsilon,t))=
 \frac{A_n^+(n!)^3 Q_+(n+1/2,t)}{2t^3(1-2t)_n(1+t)_n^2},
\quad A_n^+=\frac{\binom{2n}{n}\binom{4n}{2n}}{(-16)^n(2n+1)},
\]
where \(Q_+(m,t)=-Q(-m,t)=m[(4m-1)/(m-t)+(m-1/2-2t)/(m+2t)]\). Its first four coefficients are \(5m-3/2,0,3(4m-1)/m^2,-3(4m-1)/m^3\). The reciprocal Pochhammer quotient has second and third coefficients \(3H_n^{(2)},2H_n^{(3)}\). Thus on multiplying by \(2t^3\) the exact order two and three coefficients, divided respectively by 3 and 2, are precisely the two required arithmetic summands (including index zero). Their range \(n=0,\ldots,h-1\), \(h=(p-1)/2\), corresponds to \(k=0,-1,\ldots,1-h\), with shifted Omega index \(k-1=-1,\ldots,-h\).

For the original WZ return, normalization cancels the problematic factor \((1+n)_j\) before continuing:
\[
F(n,j)=U_nH_n(j)=(-1)^n 2(1/2+t)^2
\frac{(1+2t)_{n+j}(1-t)_n^2(1/2+2t)_j}
{(n+j+1/2+t)(1)_{n+j}(3/2)_{2n+j}},\quad
G(n,j)=s_n(j) F(n,j).
\]
Then \(F(n,j)-F(n+1,j)=G(n,j+1)-G(n,j)\). At \(n=-m-1+\epsilon\), \(F\) has a zero at \(\epsilon=0\) for \(0\le j\le m\), whereas \(j\ge m+1\) is a shifted Dougall tail with nonzero constant in general. Taking first coefficient in \(\epsilon\) gives the reflected arithmetic kernel. The boundary calculations below pay the original moduli. The finite-field alternating inverse of #9510 is reused after conjugation by the factor \(F(\epsilon,j)\), with the resulting new multiplier. The prime-square proof also pays for the first-order translation correction.

## Finite cyclic return modulo p (both coefficients; pays the full cubic branch)

For now \(p\ge5\), and put \(h=(p-1)/2,\ \mathcal P(u)=u^p-u\). For common offset \(\epsilon\), set \(f(j)=F(\epsilon,j)\), \(X(j)=\sum_{n=-h}^{-1}G(n+\epsilon,j)/f(j)\) and \(R(j)=1-F(-h+\epsilon,j)/f(j)\). These ratios are rational in \(j,t,\epsilon\) because the differences in \(n\) are integers. Normalize the common nonrational factor \(F(\epsilon,0)\) by dividing first, and restore its constant \(F(0,0)=1+2t\) after the residue step. The WZ relation is \((1-T)X=R\), \(TQ(j)=[f(j+1)/f(j)]Q(j+1)\). In \(\mathbf F_p(j,t,\epsilon)\) its \(p\)-th power is multiplication by
\[
 L(j)=\frac{\mathcal P(j+\epsilon+2t)\mathcal P(j+2t)}
 {\mathcal P(j+\epsilon)\mathcal P(j+2\epsilon)}.
\]
Consequently at j=0,
\[
 \sum_{n=-h}^{-1}G(n+\epsilon,0)
  =\frac{\sum_{j=0}^{p-1}[F(\epsilon,j)-F(-h+\epsilon,j)]}{1-L(0)}
\]
with the common normalization understood. The inverse multiplier starts as \(-2\epsilon^2/\mathcal P(2t)^2\). For j≤p−1=2h, the lower boundary \(F(-h+\epsilon,j)/F(\epsilon,0)\) has no epsilon pole at generic t (the reciprocal \((3/2+2\epsilon)_{j-2h}^{-1}\) is polynomial, and \((1+\epsilon)_{j-h}^{-1}\) has unit epsilon constant). The upper boundary has simple poles for j=h+r, 0≤r≤h, from \((3/2+2\epsilon)_{h+r}\). Their residues sum to
\[
 -\frac{(1+2t)^2}{8}\frac{\mathcal P(4t)}{4t} S(t),\qquad
 S(t)=\sum_{r=0}^h\frac{(4t)_{2r}}{(2r)!(t+r)}.
\]
Indeed the individual residue has prefactor \((1+2t)^2/[4(3/2)_{h-1}]\) times \((1+2t)_{h+r}(1/2+2t)_{h+r}/[(h+r)!r!(t+r)]\). Use \(h!(3/2)_{h-1}=-2\), \((1+2t)_h(1/2+2t)_h=\mathcal P(4t)/(4t)\) by duplication and Wilson, and the remaining duplicated factors \((2t)_r(1/2+2t)_r/[(1/2)_r r!]=(4t)_{2r}/(2r)!\).

The arithmetic parameter sum \(W(t)\) in the previous section equals \(8t^3/(1+2t)^2\) times the epsilon coefficient of the left of this operator inversion. The sign follows from \(G(n,0)=-U_n(A+CDE/(LX))\); the real accelerated summand \(b_kZQ\) is \(4G(n,0)/(1+2t)^2\). Therefore in characteristic p, \(W(t)=t^2 S(t)/\mathcal P(2t)\). For p≥5 the second and third coefficients are
\[
 [t^2]W=-H_h^{(2)}=0,\qquad [t^3]W=-4\sum_{r=1}^h H_{2r-1}/r^2+H_h^{(3)}=-12 B_{p-3}.
\]
The expansion follows from \(S=t^{-1}+\sum_{r=1}^h[2t/r^2+(8H_{2r-1}/r^2-2/r^3)t^2+O(t^3)]\). Half inverse cubes give \(H_h^{(3)}=-2B_{p-3}\) by Faulhaber's formula at 1/2. For the mixed sum, write \(H_{2r-1}=[B_{p-1}(2r)-B_{p-1}]/(p-1)\) in the field. The possibly nonintegral constant Bernoulli cancels. Once multiplied by \(r^{p-3}\) and summed to h, the only surviving Bernoulli polynomial terms have i=1 or i=p−3: all other nonzero i are even and the half-sum of an even power vanishes unless its exponent is a multiple of p−1. Term i=1 contributes \(B_{p-3}/2\) using half inverse cubes, and i=p−3 contributes \(2 B_{p-3}\) using \(\sum 1=h=-1/2\). Hence the mixed sum is \(5B_{p-3}/2\). Divide coefficients by 3 or 2 to get the original respective moduli modulo p. For p=3 the original sums are single terms 4 and −12, agreeing with −p B0/6 modulo p² and −6 B0 modulo p, respectively.


## Prime-square boundary and the quadratic coefficient

Work modulo \(p^2\), with \(p\ge5\), and keep \(t\) formally generic while extracting the small-\(\epsilon\) coefficient. The localization in \(t\) inverts all polynomials whose mod-\(p\) reduction is nonzero; \(t\)-Laurent coefficients there are taken by expanding any higher-order \(p\)-terms after inversion of the mod-\(p\) leading factor. This is the coefficientwise embedding into \((\mathbf Z/p^2\mathbf Z)((t))\). In particular \((t-cp)^{-1}=t^{-1}+cp\,t^{-2}\).

Use the same \(f,X,T\) as above, and set \(a=1/2\) in this section. The \(p\)-fold weighted shift now acts by
\[
T^p X(j)=L_p(j)X(j+p),\qquad L_p=N/D,
\]
where
\[
\begin{split}
D&=(j+1+\epsilon)_p(j+3/2+2\epsilon)_p,\\
N&=(j+1+\epsilon+2t)_p(j+1/2+2t)_p
       \frac{j+\epsilon+a+t}{j+\epsilon+a+t+p}.
\end{split}
\]
Let
\[
 B(j,\epsilon)=
 \sum_{r=0}^{p-1}\frac{F(\epsilon,j+r)-F(-h+\epsilon,j+r)}{F(\epsilon,j)}.
\]
These ratios are rational since the shifts in \(n,j\) are integers. The identity \((1-T^p)X=B\) follows by summing the first \(p\) iterates of \((1-T)X=R\). The rational Taylor formula \(X(j+p)=X(j)+p\partial_j X(j)\pmod{p^2}\) gives the local relation
\[
 X=\frac{D}{D-N}B+p\frac{N}{D-N}\partial_j X\pmod{p^2}.                         \tag{C}
\]
Here the \(X\) on the differentiated right side can be reduced modulo \(p\). The computation is rational before evaluation at \(j=0\); after clearing the indicated factors the germs in \(j,\epsilon\) at zero have denominators with unit constant over the localized \(t\)-ring. A scalar \(F(\epsilon,0)\) when used below is only a formal constant in \(j\). In fact \(F(\epsilon,0)=2(a+t)^2(1+2t)_{\epsilon}(1-t)_{\epsilon}^2/[(a+t+\epsilon)(1)_{\epsilon}(3/2)_{2\epsilon}]\) has value \(1+2t\) and its first \(\epsilon\)-coefficient can be kept formal. It cancels from the claim because \(X(0,0)=0\) in the expressions being compared.

Write \(V(j,\epsilon)=F(\epsilon,0) B(j,\epsilon)\). Split
\[
 V=V_{\rm reg}+\frac{V_{\rm tail}}{j+2\epsilon+p/2},
\]
where the tail is the upper-boundary terms with \(r=h,\ldots,p-1\) after multiplication by the displayed factor, and the regular part is the upper terms \(0\le r<h\) minus the lower terms \(0\le r<p\). The falling-factorial factors in the lower term at \(r=0,\ldots,p-1\) are regular here, exactly as in the mod-\(p\) calculation. In this split the two components are regular in \(j,\epsilon\). Also
\[
D=(j+\epsilon+p)(j+2\epsilon+p/2)\widehat D.
\]
Let \(T_0=\widehat D V_{\rm tail}/N\) and \(R_0=\widehat D V_{\rm reg}/N\), analytic in the two small variables. At \(j=0\), replacing \(D/(D-N)\) by \(-D/N\) in (C) is valid for \([\epsilon^1]\). The difference is divisible by \(D\) times the first term, where \(D(0,0)\) is zero modulo \(p^2\), \(\partial_\epsilon D(0,0)\) is divisible by \(p\), and the first term is divisible by \(p\) at \(j=\epsilon=0\). Thus the first term in \(F(\epsilon,0)X\) contributes
\(-T_0(0,0)-p\partial_\epsilon T_0(0,0)-(5p/2)R_0(0,0)\).
In the correction, \(N/(D-N)=-1+O(\epsilon^2)\) at \(j=0\) modulo \(p\). The mod-\(p\) germ for \(F(\epsilon,0)X\), through total degree two in \(j,\epsilon\), is
\(-(j+\epsilon) T_0-(j+\epsilon)(j+2\epsilon)R_0\).
Consequently the correction contributes \(p(\partial_\epsilon+\partial_j)T_0(0,0)+3p R_0(0,0)\). Combining,
\[
 [\epsilon^1]F(\epsilon,0) X(0,\epsilon)
       =-T_0(-p,0)+\frac p2\,R_0(0,0)\pmod{p^2}.                                \tag{D}
\]
In detail, the formal linear coefficient of \(F(\epsilon,0)\) in \(T_0(0,0)+p\partial_\epsilon T_0(0,0)\) cancels against the same derivative in the correction, so only its value at zero is used in (D). This also makes (D) a statement strictly in the indicated localized rational ring. On its left one can start with the rational \(X\); at \(j=0,\epsilon=0\) every negative-index term of \(X\) has the vanishing factor \((-\epsilon)_m\), for \(m=-n\) and generic \(t\).

Restore \(W(t)=8t^3(1+2t)^{-2}[\epsilon^1]F(\epsilon,0)X(0,\epsilon)\). We compute its second coefficient by treating the two terms in (D) separately.

For the first term in (D), substitution of \(j=-p,\epsilon=0\) in the tail, with \(d=p-r\), gives
\[
-\frac{T_0(-p,0)}{(1+2t)^2}
 =-\frac12\sum_{d=1}^{h+1}
 \frac{4^d(2d-2)!/(2\cdot4^{d-1})}{(1-2d+4t)_{2d}(1/2-d+t)} .
\]
For instance, the \(\widehat D\) and the restored factor \(j+2\epsilon+p/2\) replace the upper summand's two lower Pochhammers by \((1-d)_{d-1}(3/2-d)_d=(2d-2)!/(2\cdot4^{d-1})\). The two remaining upper Pochhammers downstream of \(r\) in the denominator combine by duplication to \(4^{-d}(1-2d+4t)_{2d}\). The factors \(F(0,0)=1+2t\) and \(1/2+t\) from the ratio with \(N\) give the displayed \(1/2\).
Multiplying by \(8t^3\), the quadratic coefficient from \(d\le h\) is \(-4\sum_{d=1}^h(2d-1)^{-2}\). For \(d=h+1\), the summand of the displayed sum, before \(-1/2\), reduces to
\[
 \frac{2}{(4t)(4t-p)(t-p/2)}
       \prod_{i=1}^{p-1}(1-4t/i)^{-1}
 \equiv\frac{1}{8t^3}\left(1+\frac{3p}{4t}\right)
       \prod_{i=1}^{p-1}(1-4t/i)^{-1}\pmod{p^2}.
\]
Its residue at \(t=0\) in the indicated Laurent ring is \(H_{p-1}^{(2)}\pmod{p^2}\). The coefficient of \(t^2\) of the product is \(8((H_{p-1}^{(1)})^2+H_{p-1}^{(2)})\); its \(t^3\) coefficient vanishes modulo \(p\). Write \(b=B_{p-3}\). We use
\(H_{p-1}^{(2)}\equiv 2pb/3,\ H_h^{(2)}\equiv7pb/3\pmod{p^2}\), recorded for all \(p>3\) in [Sun–Zhao, Lemma 2.1 proof](https://arxiv.org/pdf/0911.4433v8#page=3), and the elementary full first and third inverse-power sums vanish modulo \(p\). The first contribution is therefore
\[
 -4\bigl(2H_{p-1}^{(2)}-H_h^{(2)}/4\bigr)=-3pb\pmod{p^2}.                     \tag{E}
\]

For the second term in (D), \(\widehat D(0,0)\equiv1\pmod p\) by Wilson on the two complete unit products. Also \(N(0,0)=\mathcal P(2t)^2\equiv4t^2+O(t^{p+1})\pmod p\). There are no powers below \(t^{-2}\) in \(V_{\rm reg}(0,0)/(1+2t)^2\); the end of the lower boundary is \(O(t^{-2})\), as is explicit below. Because \(p-1\ge4\), using \(4t^2\) alone in place of \(\mathcal P(2t)^2\) cannot affect the relevant coefficient. Thus the second contribution to \([t^2]W\) is
\[
 p[t^1]\frac{V_{\rm reg}(0,0)}{(1+2t)^2}.                                      \tag{F}
\]
The upper regular terms \(r<h\) have normalized summands
\((1+4t)_{2r}/[(2r)!(2r+1)(2r+1+2t)]\).
Their coefficient sum is
\(4\sum_{j\ {\rm odd}}H_{j-1}^{(1)}/j^2-2\sum_{j\ {\rm odd}}j^{-3}=b\),
where \(1\le j<p\). For the first odd sum reflect \(j\mapsto p-j=2r\) and use
\(H_{j-1}^{(1)}\equiv H_{p-j}^{(1)}\) and the mixed sum \(5b/2\) above. It equals \(3b/8\); the second sum equals \(b/4\).

Here is the evaluation of the lower regular part. The terms of \(F(-h,r)\) with \(r<h\) vanish as rational functions in \(t\). Set \(r=h+l\) in those remaining. Since
\((3/2)_{l-h}^{-1}=(h+1)!/(l+1)!\) and
\((1/2+2t)_h=(-1)^h(1-2t)_h\) modulo \(p\), the lower sum divided by \((1+2t)^2\) is
\[
 L(t)=\frac C2\sum_{l=0}^h
      \frac{(1+2t)_l(2t)_l}{l!(l+1)!(l+1/2+t)},
 \qquad C=\frac{(h+1)!(1-2t)_h}{(t)_h^2}.
\]
Put \(u=2t,\ H=H_h^{(1)},\ J=H_h^{(3)}=-2b,\ F_l(u)=(u)_l^2/(l!)^2,\ c(u)=2u^2 C\). As \(h=-1/2\) in the field, \(c(0)=1\) and
\[
 \log c(u)=-2(H+1)u-u^2-\left(\tfrac5{12}J+\tfrac23\right)u^3+O(u^4).
\]
This follows by expanding \((1-u)_h\) and \((1+u/(2i))^{-2}\) for \(1\le i<h\), using \(H_h^{(2)}=0\). Partial fractions in \(l\) give
\[
 [t]L(t)=[u^4]\left\{c(u)\sum_{l=0}^h F_l(u)
               \left(\frac1{l+1}-\frac1{2l+u+1}\right)\right\}.                 \tag{G}
\]
For \(1\le l<h\), let \(A_l=H_{l-1}^{(1)}-H,\ D_l=H_l^{(1)}-H,\ v_l=2l+1\). The coefficient of \(u^4\) at \(l\) in (G) is
\[
 \frac{2A_l^2-H_{l-1}^{(2)}}{l}+\frac{2D_l^2-H_l^{(2)}}{l+1}
 -\frac{4(2D_l^2-H_l^{(2)})}{v_l}
 +\frac{2A_l}{l^2}+\frac{8D_l}{v_l^2}-\frac4{v_l^3}.                            \tag{H}
\]
For verification, in \(cF_l\), after factoring \(u^2/l^2\), the linear coefficient is \(2(A_l-1)\) and the quadratic coefficient is \(2(A_l-1)^2-H_{l-1}^{(2)}-1\). Substitution in (G) and clearing \(l^3(l+1)(2l+1)^3\) yields (H).

At \(l=0\), retain in (H) all terms not involving an inverse of \(l\). Its value is \(-6H^2-8H-4\). The exact \(l=0\) contribution differs by \(-4H^3/3-5J/12\), using \(1-(1+u)^{-1}\) and the displayed log. The exact \(l=h\) contribution is \(-8-J\). Indeed at \(l=h\), after factoring \(u^2/h^2\) from \(c F_h\), the log coefficients are \(2,3,J/4+14/3\), hence ordinary coefficients at degrees \(2,3\) are \(5,12+J/4\). The factor \(1/(h+1)-1/u\) gives the asserted endpoint. To extend the first and fourth terms in (H) to \(l=h\), their added terms are \(-24\) and \(16\), so the endpoint combination leaves \(-J\). Shift the second term's \(l+1\) index. Over the full half range the two sums involving \(A_l\) then contribute \(4H^3/3+2J/3\): expand the squares by the stuffle formulas \(H_h(1,1)=H^2/2\), \(H_h(1,1,1)=(H^3+2J)/6\), \(H_h(2,1)+H_h(1,2)=-J\), where the multiindex is summed over increasing indices.

For the odd terms in (H), \(D_l=-2\sum_{i>v_l,\ i\text{ even}}i^{-1}\) and \(H_l^{(2)}=-4\sum_{i>v_l,\ i\text{ even}}i^{-2}\). Denote increasing-index harmonic sums over prescribed parities by \(M(\text{parities};\text{exponents})\) with \(O,E\) for odd, even. Collecting the odd terms and the endpoint constants just evaluated gives
\[
 [t]L=-64 M(OEE;111)-48M(OE;12)-16M(OE;21)-4M(O;3)-\tfrac34J.
\]
The respective \(M\)'s are \(-3b/16,\ 7b/16,\ -7b/16,\ b/4\). To check, insert \((1\pm(-1)^j)/2\) at each index and use [Tauraso, Corollaries 2.4–2.5 and Theorem 2.1](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v17i1r16/pdf#page=6). In signed-index notation, the depth-two odd-even sum is \(\tfrac14(H(1,2)+H(1,-2)-H(-1,2)-H(-1,-2))=7b/16\); reversing both indices gives the other. In the depth-three case, the unsigned \(H(1,1,1)=0\), the outer single-sign terms cancel, and \(8M(OEE;111)=H(1,-1,1)-2H(-1,-1,1)-H(-1,-1,-1)\). The three Fermat-quotient terms cancel, leaving \(-3b/2\). The singleton odd cube follows by reflection of the even cube. This proves \([t]L=-3b/2\) and (F) equals \(5pb/2\).

Combining (E) and (F) gives \([t^2]W=-pb/2\), so the required arithmetic quadratic coefficient is \(-pb/6\bmod p^2\). The cubic branch was already proved at its full requested modulus. For \(p=3\), the first residue class is \(4\bmod9\), equal to \(-1/2\bmod9\), and the second is \(-12\equiv-6\pmod3\).

## Precedence and proof transfer

The real pair is included in the parent of Chu–Zhang, *Mathematics of Computation* 83 (2014), Thm. 9, after the displayed parameter substitution and coefficient return. Rahman/Chu-style acceleration alone supplies no prime-square endpoint identity. The arithmetic transfer actually applies the cyclic weighted inverse from #9512, which itself specializes the cyclic return used for #9510, to the reflected Dougall kernel. The mod-\(p^2\) correction (D) pays for the failure of \(j+p\) to equal \(j\) there. The constants follow from the parity moments above. No same-scope published arithmetic result was identified in the sources inspected.
