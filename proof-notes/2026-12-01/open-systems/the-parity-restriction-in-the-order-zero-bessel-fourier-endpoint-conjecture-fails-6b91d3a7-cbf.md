# The parity restriction in the order-zero Bessel–Fourier endpoint conjecture fails

[Research question card](../../../problems/open-systems/the-parity-restriction-in-the-order-zero-bessel-fourier-endpoint-conjecture-fails-6b91d3a7-cbf.md)

## Original problem

For each nonnegative sequence a_m going to zero, can a weighted-L1 radial function dominate the order-zero endpoint coefficients on exactly the prescribed odd or even subsequence, with the other parity vanishing?

Both parity choices, same weighted L1([0,1],r dr) as Corollary 5.2; indices j_m, j_2m and j_2m+1 interpreted just as in published conjecture, all m.

[JMAA 559 (2026) 130440, Sec 5 Conjecture 2, printed p.12, and Warwick thesis Sec 5.5 Conjecture 4 p.88](https://wrap.warwick.ac.uk/id/eprint/199656/1/1-s2.0-S0022247X26000521-main.pdf#page=12)

## Result

Ryan L. Acosta Babb, JMAA 559 (2026), 130440, §5, Conjecture 2, and the same order-zero problem in the Warwick thesis, §5.5, Conjecture 4. Both choices of retained coefficient parity are impossible for the same explicit nonnegative null sequence. The obstruction holds for all functions in the original $L^1([0,1],r\,dr)$ class.

## Proof and verification

**Scope.** Ryan L. Acosta Babb, JMAA 559 (2026), 130440, §5, Conjecture 2, and the same order-zero problem in the Warwick thesis, §5.5, Conjecture 4. Both choices of retained coefficient parity are impossible for the same explicit nonnegative null sequence. The obstruction holds for all functions in the original \(L^1([0,1],r\,dr)\) class.

## 1. The precise claim

Let \(j_n\) be the \(n\)-th positive zero of \(J_0\) and write the source's coefficient of \(f\in L^1([0,1],r\,dr)\) as
\[
f_n=\frac{2}{J_1(j_n)^2}\int_0^1 f(r)J_0(j_n r)\,r\,dr.
\]
For each nonnegative null sequence \(a_m\), the published conjecture asks for either \(f_{2m}=0\) and \(f_{2m+1}\ge\sqrt{j_m}\,a_m\), or \(f_{2m+1}=0\) and \(f_{2m}\ge\sqrt{j_{2m}}\,a_m\), at every indicated positive \(m\). The analysis below allows an arbitrary coefficient \(f_1\) in either interpretation of the indexing.

## 2. A necessary summability condition

Suppose that for all \(n\ge n_0\), \(f_n\ge0\) on one parity and vanishes on the other. Then
\[
\sum_{n\ge n_0}\frac{|J_1(j_n)|}{j_n}\,f_n<\infty. \tag{1}
\]

To prove this, take the Dirichlet heat semigroup \(P_t\) on the unit disk, and restrict its action on \(1\) to the radial coordinate \(r\). The constant is in the radial \(L^2\) space with measure \(r\,dr\). The heat maximum principle gives \(0\le (P_t1)(r)\le1\) for \(t>0\), for instance by first applying it to smooth radial initial data between zero and one with support in the disk and then taking the \(L^2\) limit.

The radial Dirichlet eigenfunctions are \(J_0(j_n r)\) with eigenvalues \(j_n^2\) for the negative Laplacian. The standard Dirichlet spectral theorem, restricted to radial functions, gives the expansion
\[
P_t1(r)=\sum_{n\ge1}e^{-tj_n^2}\frac{2}{j_n J_1(j_n)}J_0(j_n r), \tag{2}
\]
using the coefficient of \(1\), obtained from \((sJ_1(s))'=sJ_0(s)\) and the source's normalization. In detail \(\int_0^1 J_0(j_n r)r\,dr=J_1(j_n)/j_n\) and \(\int_0^1 J_0(j_n r)^2r\,dr=J_1(j_n)^2/2\). Completeness is the radial part of completeness of the Dirichlet disk basis. The classical Bessel estimates recalled as Eq. (2.5)–(2.6) in the article give \(j_n\sim\pi n\) and \(|J_1(j_n)|\sim\sqrt{2/(\pi j_n)}\). With \(|J_0|\le1\) on the real axis these also give absolute uniform convergence of (2) at every \(t>0\), so its representative is bounded as above and the series can be integrated against any original \(f\).

Consequently
\[
\left|\sum_{n\ge1}e^{-tj_n^2}\frac{J_1(j_n)}{j_n}f_n\right|
=\left|\int_0^1 f(r)(P_t1)(r)\,r\,dr\right|
\le\int_0^1|f(r)|\,r\,dr. \tag{3}
\]
Since \(J_1=-J_0'\), the roots of \(J_0\) are simple, and \(J_0(0)=1\), \(\operatorname{sgn}J_1(j_n)=(-1)^{n+1}\). Thus every nonzero summand with \(n\ge n_0\) in (3) has the same sign. The whole nonnegative tail is bounded by \(\|f\|_{L^1(r\,dr)}+\sum_{n<n_0}|J_1(j_n)f_n|/j_n\), uniformly in \(t\). As \(t\) decreases to zero, monotone convergence gives (1). This uses the smoothed series and the maximum principle, so it requires no convergence or uniform operator bounds for the ordinary partial sums.

## 3. One sequence rules out both choices

Take \(a_m=1/\log(m+1)\) for \(m\ge1\). In the odd branch, the contribution to (1) at \(n=2m+1\) is at least
\[
\frac{|J_1(j_{2m+1})|\sqrt{j_m}}{j_{2m+1}}\,a_m
\ \ge\ \frac{c}{m\log(m+1)}
\]
for all sufficiently large \(m\), since \(j_m\sim\pi m\) and \(|J_1(j_n)|\sim\sqrt{2/(\pi j_n)}\). In the even branch the contribution at \(n=2m\) is at least
\[
\frac{|J_1(j_{2m})|}{\sqrt{j_{2m}}}\,a_m
\ \ge\ \frac{c'}{m\log(m+1)}
\]
for some \(c'>0\) and large \(m\). Both lower bounds have divergent sums. This contradicts (1) for either retained parity. Replacing the odd-branch normalization by \(\sqrt{j_{2m+1}}\), if that is the intended form, leaves the same contradiction. More generally every sequence realized by either branch must have \(\sum_m a_m/m<\infty\).

## Source and scope

- The published §5 calculation in the proof of Proposition 5.3 already uses the alternating signs of \(J_1(j_n)/j_n\) to infer large ordinary partial-sum norms from the hypothetical coefficients. Equation (3) adds a uniformly contractive summation procedure and therefore an obstruction to the coefficients themselves. [Published article, Warwick accepted archive mirror](https://wrap.warwick.ac.uk/id/eprint/199656/1/1-s2.0-S0022247X26000521-main.pdf#page=12), [thesis §5.5](https://wrap.warwick.ac.uk/id/eprint/190579/1/WRAP_Theses_AcostaBabb_2024.pdf#page=98).
- The public two-mode weighted-kernel counterexample explicitly leaves the endpoint parity question undecided. The separate unrestricted endpoint construction \(#2018\) does not impose any vanishing subsequence. Bounded exact-author/title and GitHub/Lean searches found these nearby results and no prior refutation of the parity requirement. [Public kernel refutation and scope](https://www.trureturing.org/research/ab2410/).
