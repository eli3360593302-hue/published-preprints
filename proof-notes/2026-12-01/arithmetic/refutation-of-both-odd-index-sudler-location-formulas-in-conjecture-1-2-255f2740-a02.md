# Refutation of both odd-index Sudler location formulas in Conjecture 1.2

[Research question card](../../../problems/arithmetic/refutation-of-both-odd-index-sudler-location-formulas-in-conjecture-1-2-255f2740-a02.md)

## Original problem

Put P_n(q)=product_{j=1}^n(1-q^j), let L(n) be the least maximizing index of the absolute coefficient. For all integers k>=0, does L(391+62624k)=980441344k^2+12238861k+38194, and L(5909+68324k)=980441344k^2+185018477k+8728680? The nearby period discussion implies a likely intended 62624 on the left of the 5909 formula; treat it separately and verify either interpretation.

n is an odd positive integer on the respective printed arithmetic progressions. Absolute values and least index as in source. Preserve both printed formulas and the internally indicated alternative period; no inferred author correction.

[https://www.tandfonline.com/doi/abs/10.1080/10586458.2020.1776177](https://www.tandfonline.com/doi/abs/10.1080/10586458.2020.1776177)

## Result

Both printed branches of Berkovich–Uncu Conjecture 1.2 fail at the admissible integer $k=10^{40}$, and in fact at every $k\ge10^{40}$. The 5909 branch also fails after replacing 68324 on its left side by the likely intended 62624. For each comparison a coefficient closer to the first sine maximum has strictly larger absolute value than the designated coefficient. The proof does not require that the competitor be the true maximizing index.

## Proof and verification

**Scope.** Both printed branches of Berkovich–Uncu Conjecture 1.2 fail at the admissible integer \(k=10^{40}\), and in fact at every \(k\ge10^{40}\). The 5909 branch also fails after replacing 68324 on its left side by the likely intended 62624. For each comparison a coefficient closer to the first sine maximum has strictly larger absolute value than the designated coefficient. The proof does not require that the competitor be the true maximizing index.

## 1. Original formulas and inputs

Let \(P_n(q)=\prod_{j=1}^n(1-q^j)=\sum a_{n,\ell}q^\ell\), \(C_n=n(n+1)/4\), and \(L(n)\) be the least index with largest absolute coefficient. In *Experimental Mathematics* 32 (2023), 82–87, Conjecture 1.2 (https://doi.org/10.1080/10586458.2020.1776177), the two formulas for all \(k\ge0\) are
\[
\begin{split}
L(391+62624k)&=980441344k^2+12238861k+38194,\\
L(5909+68324k)&=980441344k^2+185018477k+8728680.
\end{split}
\tag{1}
\]
The RICAM report https://www.ricam.oeaw.ac.at/files/reports/20/rep20-15.pdf lists these with center terms in Conjecture 3.4. The adjacent 62624-period discussion and Conjecture 3.5 with \(r=0\) give a separate reason to assess 62624 in place of 68324. We test the printed and the modified assertion independently. The original computation extended to \(n=75000\); this proof supplies witnesses beyond that range.

The later study by Berkovich and Uncu, https://arxiv.org/html/2611.36662v1, concerns strict increase of the maximum magnitude. We use its Proposition 3.2(i) to locate the positive first-arc saddle, and its Proposition 5.1 to control the other arcs. The author repository is https://github.com/akuncu/MaxCoeff. The present proof rests on a phase comparison at distinct positions, rather than monotonicity in \(n\).

## 2. The real constant, with a strict separation

Put
\[
 L_0(x)=\log(2\sin\pi x),\qquad
 \Lambda(x)=\int_0^x L_0(u)\,du,\qquad H(x)=xL_0(x)-\Lambda(x)
\]
for \(0<x<1\). On \((1/2,1)\), \(H'(x)=\pi x\cot(\pi x)<0\). This function has exactly one zero \(x_0\) in \((1/2,1)\): \(H(1/2)=\frac12\log2>0\) by the integral of \(L_0\) over \([0,1]\) being zero and the symmetry about \(1/2\), and \(H(x)\to-\infty\) at 1.

The common slope of the two proposed center offsets at stride 62624 is \(c=19787/62624\). Let \(x_{\mathrm p}=1/(4c)=15656/19787\). The exact certificate establishes
\[
 H(x_{\mathrm p})>2\cdot10^{-8},\qquad H(41/50)<0.
\tag{2}
\]
For traceability, write \(y=1-x\). Using the sine product and \(\Lambda(x)=-\Lambda(y)\) gives
\[
 H(x)=\log(2\pi y)-y
 -\sum_{j\ge1}\frac{\zeta(2j)}{j}y^{2j}
       \left(x+\frac{y}{2j+1}\right).
\tag{3}
\]
Indeed \(\log(2\sin\pi y)=\log(2\pi y)-\sum_{j\ge1}\zeta(2j)y^{2j}/j\), and integration from 0 yields the displayed factor. For the two positive arguments \(y<1/4\) the series is absolutely convergent, and the tail after term 12 is bounded by \(2y^{26}/(13(1-y^2))\) using \(\zeta(2j)\le2\). The certificate encloses \(\pi\) via Machin's formula and alternating rational arctangent sums, uses the exact Bernoulli formula for even zeta values, and encloses the logarithm by the rational \(\operatorname{artanh}\) series with geometric tail. All operations are by fractions. It gives \(H(x_{\mathrm p})\in[263351717,263351718]\,10^{-16}\). It separately checks \(H(41/50)<0\).

In particular \(0.78<x_{\mathrm p}<x_0<0.82\). Throughout \([0.78,0.82]\), \(\sin\pi x\ge0.36\): use symmetry and \(\sin\pi u\ge2u\) for \(0\le u\le1/2\). Thus \(|H'|<10\), so (2) implies \(x_0-x_{\mathrm p}>2\cdot10^{-9}\). It follows that
\[
 1-\big|\sin(2\pi c x_0)\big|>10^{-18}.
\tag{4}
\]
In fact \(2\pi c x_0=\pi/2+\Delta\) with \(\Delta=\pi(x_0-x_{\mathrm p})/(2x_{\mathrm p})\in(0,\pi/2)\), and \(1-\cos\Delta=2\sin^2(\Delta/2)\ge2(\Delta/\pi)^2\).

## 3. Coefficient comparison at the same \(n\)

On the positive first arc \(0<\theta<2\pi/n\) write \(F_n(\theta)=|P_n(e^{i\theta})|>0\) and \(\varphi_n=\log F_n\). Let \(\theta_n\) be its unique maximum there and \(x_n=n\theta_n/(2\pi)\). The cited Proposition 3.2(i) gives \(x_n\in[0.790624,0.791829]\) for \(n\ge2000\). From \(\varphi'_n(\theta_n)=0\),
\[
 0=\frac1n\sum_{j=1}^n g_{x_n}(j/n),
 \quad g_x(t)=\pi t\cot(\pi xt),\quad g_x(0)=1/x .
\]
On \([0,1]\), \(g_x\) decreases in \(t\): its derivative has the sign of \(\sin(\pi xt)\cos(\pi xt)-\pi xt\). Thus the right-endpoint Riemann sum differs from the integral by at most \((g_x(0)-g_x(1))/n<12/n\) for \(0.78\le x\le0.82\). The integral is \(H(x)/x^2\) by integration by parts, and its derivative with respect to \(x\) is at most \(-\pi^2/3<-3\), by differentiating under the integral and using \(\sin^2(\pi xt)\le1\). Hence \(|x_n-x_0|<4/n\).

On the first arc, \(-\varphi_n''(\theta)=\sum_{j=1}^n j^2/(4\sin^2(j\theta/2))\ge n^3/12\). On the smaller interval \(|\theta-\theta_n|\le n^{-3/2}\), the scaled argument \(n\theta/(2\pi)\) stays in \([3/4,5/6]\) for \(n\ge2000\). There \(\sin(j\theta/2)\ge(3/10)j/n\), since \(\sin(\pi u)\ge2\min(u,1-u)\ge2u/5\) for \(0\le u\le5/6\). Therefore \(-\varphi_n''(\theta)<3n^3\) on that small interval. Put \(V_n=F_n(\theta_n)\) and \(J_n=\int_0^{2\pi/n}F_n(\theta)\,d\theta\). Taylor inequalities from these two curvature bounds give
\[
 J_n\ge 2e^{-3/2}V_n n^{-3/2}>\tfrac25 V_n n^{-3/2},
 \qquad
 \frac{\int_0^{2\pi/n}|\theta-\theta_n|F_n(\theta)\,d\theta}{J_n}
 \le 60 n^{-3/2}.
\tag{5}
\]
For the second inequality integrate \(|t|e^{-n^3 t^2/24}\) over the real line and use the first bound.

For any integral exponent \(\ell\) let \(j=C_n-\ell\), allowing half integers. For odd \(n\), Fourier inversion and the identity \(1-e^{ir\theta}=-2i\,e^{ir\theta/2}\sin(r\theta/2)\) give, with a sign independent of \(\ell\), the first-arc contribution
\[
 (\pm1)\pi^{-1}\int_0^{2\pi/n} F_n(\theta)\sin(j\theta)\,d\theta.
\]
The negative arc gives the conjugate of the original product integrand and is accounted for by the factor \(1/\pi\). The remaining part has absolute size at most \(V_n e^{-0.02208n}\) by the cited Proposition 5.1. Upon dividing by \(J_n/\pi\) its effect is bounded by
\[
 10^{15}n^{-9/2}
\]
for \(n\ge2000\): use (5), \(0.02208>1/50\), and \(e^{-u}\le 6!/u^6\) for \(u>0\). Thus for odd \(n\ge10^6\) and \(|j|\le n\), using (5) and \(|x_n-x_0|<4/n\) yields
\[
 \left|\frac{\pi |a_{n,\ell}|}{J_n}
        -\left|\sin(2\pi x_0 j/n)\right|\right|
 \le \frac{200}{\sqrt n}.
\tag{6}
\]
The two contributions from the positive arc are bounded by \(60|j|/n^{3/2}\) and \(2\pi |j|\cdot |x_n-x_0|/n\), by the sine Lipschitz bound. The constants in (6) leave room for the stated minor-arc term.

Large offsets can instead be bounded directly. Concavity of \(\varphi_n\) implies \(F_n\) increases to its unique maximum and then decreases to zero, with zero at both endpoints. Integrating \(F_n(\theta)e^{ij\theta}\) by parts gives absolute bound \(2V_n/|j|\) for \(j\ne0\) by total variation. Consequently
\[
 \frac{\pi |a_{n,\ell}|}{J_n}
 \le 5 n^{3/2}/|j| + 10^{15}n^{-9/2}.
\tag{7}
\]

## 4. Return to the printed assertions

For either stride-62624 progression with \(n_*\in\{391,5909\}\), the nominated index is \(C_n-d_*-19787k\), where \(d_*=124\) or \(3735/2\), respectively. This is the first printed formula and the stride-corrected 5909 formula. Thus \(|j/n-c|<10^4/n\); both offsets are below \(n\) for \(n\ge10^6\). By (4), (6) and \(\pi<4\) their normalized coefficient sizes are at most
\[
 1-10^{-18}+10^5/n+200/\sqrt n .
\]
Let \(\ell_*\) be a closest integer to \(C_n-n/(4x_0)\). This is an admissible coefficient index for these \(n\). For it \(|j/n-1/(4x_0)|\le1/(2n)\), so (6) gives normalized size at least \(1-4/n-200/\sqrt n\). The competitor's lower bound strictly exceeds the nominated upper bound for every \(n\ge10^{44}\).

For the literal printed 5909 progression let \(n=5909+68324k\) and \(n'=5909+62624k\). The printed right side is \(\ell=C_{n'}-3735/2-19787k\). For \(k\ge1\), \(n-n'=5700k\ge n/14\), since \(n\le74233k\). Hence \(j=C_n-\ell\ge n^2/56\). Formula (7) bounds the nominated normalized coefficient by \(280/\sqrt n+10^{15}n^{-9/2}\); the same first-sine competitor from (6) has larger size for \(n\ge10^{44}\).

For every \(k\ge10^{40}\), each relevant \(n\) is odd and at least \(10^{44}\). All chosen competitors lie in the coefficient range. The strict inequalities exclude the nominated index even as a tied maximizer, so they apply to the least-index convention in the original statements. The same argument applies to the printed case and the stride-62624 reading without relying on a correction of the source.
