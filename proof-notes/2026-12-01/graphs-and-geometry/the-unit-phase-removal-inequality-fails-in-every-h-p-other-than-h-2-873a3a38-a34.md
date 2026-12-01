# The unit-phase removal inequality fails in every H^p other than H^2

[Research question card](../../../problems/graphs-and-geometry/the-unit-phase-removal-inequality-fails-in-every-h-p-other-than-h-2-873a3a38-a34.md)

## Original problem

For f∈H^p(D) with f(0)≠0 and every nonconstant inner J, is there |c|=1 with ||1−Jf||_p>||1−cf||_p?

[Conjecture 4.3, p. 12](https://arxiv.org/abs/2511.08000)

## Result

Bénéteau–Cheng–Felder–Khavinson–Manolaki–Maronikolakis [arXiv:2511.08000v2, §4 Conjecture 4.3 p.12](https://arxiv.org/html/2511.08000v2), [Canad. J. Math., DOI 10.4153/S0008414X26102065](https://doi.org/10.4153/S0008414X26102065) asks if, whenever $1<p<\infty$, $f\in H^p$, $f(0)\ne0$, and $J$ is nonconstant inner, there is some $|c|=1$ with $\|1-Jf\|_p>\|1-cf\|_p$. The answer is no. For each fixed $p\ne2$ in the printed range, there is a real polynomial $f$, $f(0)>0$, and a one-zero finite Blaschke factor (also available with $J(0)\ne0$) for which the reversed strict inequality holds simultaneously for every unit phase $c$.

## Proof and verification

**Scope.** Bénéteau–Cheng–Felder–Khavinson–Manolaki–Maronikolakis [arXiv:2511.08000v2, §4 Conjecture 4.3 p.12](https://arxiv.org/html/2511.08000v2), [Canad. J. Math., DOI 10.4153/S0008414X26102065](https://doi.org/10.4153/S0008414X26102065) asks if, whenever \(1<p<\infty\), \(f\in H^p\), \(f(0)\ne0\), and \(J\) is nonconstant inner, there is some \(|c|=1\) with \(\|1-Jf\|_p>\|1-cf\|_p\). The answer is no. For each fixed \(p\ne2\) in the printed range, there is a real polynomial \(f\), \(f(0)>0\), and a one-zero finite Blaschke factor (also available with \(J(0)\ne0\)) for which the reversed strict inequality holds simultaneously for every unit phase \(c\).

**Prior.** Proposition 4.1 of the original settles \(p=2\) positively. Its Theorem 3.4 concerns the distance to an entire invariant subspace, with free outer multiplier. Section 4 Conjecture 4.3 fixes the multiplier to one unit phase, so that result does not imply this comparison. Proposition 4.2 discusses a different comparison over arbitrary nonzero complex scalars and its conditional consequence for optimal polynomial approximants. Proposition 4.4 concerns a neighborhood of \(p=2\) for fixed data. The [Cambridge record](https://www.cambridge.org/core/journals/canadian-journal-of-mathematics/article/abs/metric-projections-zeros-of-optimal-polynomial-approximants-and-some-extremal-problems-in-hardy-spaces/6F4B8A2363CB85AE22AEA8A349244633) exposed metadata/abstract rather than the full accepted article; I verified the actual conjecture in public arXiv v1 and v2. Author publication lists at [Maronikolakis](https://conmaro.github.io/publications/) and [Felder CV](https://c-felder.github.io/CFelder_CV.pdf), as well as arXiv, Clawrxiv, Hexagon, MathDB, GitHub/Lean and citation/alias queries, supplied no same-contract resolution. [Bénéteau–Khavinson–Seco 2405.16943](https://arxiv.org/abs/2405.16943) and [Navío–Seco 2609.37180](https://arxiv.org/abs/2609.37180) concern bidisk affine approximants in other settings. I make no claim about arbitrary-modulus \(c\) or the zero location of optimal polynomial approximants.

## Explicit fourth-power witness

All integrals below use normalized arc measure on the unit circle. For any bounded analytic \(g\), expanding \((1-g)^2(1-\bar g)^2\) gives
\[
\|1-g\|_4^4
=1+4\|g\|_2^2+\|g\|_4^4
+2\Re\int g^2-4\Re\int (g+g^2\bar g).
\]
Take \(e=1/10\), \(f=e+z+z^3\), and \(J=z\). The first three terms agree for \(g=Jf\) and \(g=cf\) since \(|J|=|c|=1\) on the circle. Matching Fourier powers, \(\int f=e\), \(\int f^2=e^2\), \(\int f^2\bar f=e^3+4e\), and \(\int z f^2\bar f=1+e^2\). Also \(\int zf=\int(zf)^2=0\). Therefore for all \(|c|=1\),
\[
\begin{aligned}
\|1-cf\|_4^4-\|1-zf\|_4^4
&=2e^2\Re(c^2)-4(e^3+5e)\Re(c)+4(1+e^2)\\
&\ge 4+2e^2-4e^3-20e={252\over125}>0 .
\end{aligned}
\]
If \(J(0)\ne0\) is desired, take \(J(z)=(z-a)/(1-az)\) with \(a=1/1000\). On the unit circle \(|J-z|\le2a/(1-a)=2/999\). Both \(|1-Jf|\) and \(|1-zf|\) are bounded by \(31/10\); the change in their fourth powers after integration is at most \(4(31/10)^3(21/10)(2/999)<1\). The uniform gap remains positive.

## Every prescribed p other than two

Let \(F=z+z^3\), \(\beta=p/2\), and work first with \(f_\delta=\delta F\), \(\delta>0\). Both \(G=cF\) and \(G=JF\) below have zero constant term, are bounded with \(\|G\|_\infty\le2\), and have the same \(L^2\)-norm. Uniformly for any such analytic \(G\), the binomial expansion for \(\delta\le1/4\) gives
\[
\|1-\delta G\|_p^p
=1+\beta^2\delta^2\|G\|_2^2
-\beta^2(\beta-1)\delta^3\Re\int G^2\bar G
+O_p(\delta^4).
\]
In detail, use \((1-\delta G)^\beta(1-\delta\bar G)^\beta\) with the analytic branch in \(1-\delta G\) centered at \(1\). Every integrated pure nonconstant power of \(G\) or \(\bar G\) is zero. The quadratic term is the pair of first-order coefficients; the cubic term pairs the second-order coefficient \(\beta(\beta-1)/2\) with the first-order coefficient \(-\beta\) and its conjugate. The remainder bound is uniform since the two convergent power series are evaluated at arguments of absolute value at most \(1/2\); all total degrees at least four are bounded by a constant depending only on \(\beta\) times \(\delta^4\).

For \(G=cF\), \(\int G^2\bar G=c\int F^2\bar F=0\) because \(F^2\) has degrees \(2,4,6\) and \(F\) has degrees \(1,3\). For \(G=JF\), take \(J=\sigma z\), with \(\sigma=\operatorname{sign}(\beta-1)\). Since \(|J|=1\), \(\int G^2\bar G=\int JF^2\bar F=\sigma\). Thus the cubic term gives a positive uniform gap
\[
\|1-cf_\delta\|_p^p-\|1-Jf_\delta\|_p^p
=\beta^2|\beta-1|\delta^3+O_p(\delta^4)
\]
for sufficiently small \(\delta>0\). After fixing such a \(\delta\), add a sufficiently small positive real constant \(e\) to \(f_\delta\). For all \(c\) and \(J\) here, the power integral changes by at most \(pC^{p-1}e\), where \(C\) bounds both pointwise absolute values before and after the perturbation. This preserves strictness and gives \(f(0)=e\). The same bound proves that \(J\) can then be replaced by \(\sigma(z-a)/(1-az)\) for sufficiently small \(a>0\).

Finally, at \(p=2\) the original proposition applies: for \(c f(0)=|f(0)|\), \(\|1-Jf\|_2^2-\|1-cf\|_2^2=2(|f(0)|-\Re(J(0)f(0)))>0\). Thus \(p=2\) is the only exponent in \((1,\infty)\) where the asserted universal comparison is true.
