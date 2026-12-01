# A strongly convex drift whose Brownian GCM slope is not unimodal at zero

[Research question card](../../../problems/quantum-information/a-strongly-convex-drift-whose-brownian-gcm-slope-is-not-unimodal-at-zero-e7e0a04b-7a0.md)

## Original problem

Let B be standard two-sided Brownian motion on R with B(0)=0. For every deterministic function d:R→[0,∞) with d(0)=0 that is μ-strongly convex for some μ>0, let Z_d be the left slope at 0 of the greatest convex minorant of t↦B(t)+d(t) on R. Symmetry about zero is known when d is even. Is the distribution of Z_d unimodal with mode 0 for every such d, including those that are not even (that is, is its distribution function convex on (-∞,0) and concave on (0,∞))?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 5, Discussion; quote: "Another interesting direction would be to understand the unimodality of the slGCM distribution. From the plots of the limiting distribution in our examples, we conjecture that unimodality at zero holds true for the slGCM for any non-negative strongly convex drift function which is zero at zero. This would allow us to use unimodal HulC from Kuchibhotla et al. (2021) for asymptotically valid inference."](https://arxiv.org/abs/2310.20058)

## Result

**Answer.** No. A counterexample is $d(t)=t^2+2(t)_+$. It has $d(0)=0$, $d\ge0$, and $d(t)-t^2$ is convex, so its strong convexity parameter can be taken to be 2. A sequence of smooth strongly convex approximations also eventually violates the claimed unimodality.

## Proof and verification

**Original problem.** Mallick–Sarkar–Kuchibhotla, [arXiv:2310.20058v3, §5 Discussion, last paragraph on unimodality](https://arxiv.org/html/2310.20058v3#S5). The same original question is in [v2, §5](https://arxiv.org/html/2310.20058v2#S5). Given any nonnegative strongly convex drift \(d\) with \(d(0)=0\), is the distribution of the left slope at zero of the greatest convex minorant (GCM) of standard two-sided Brownian motion plus \(d\) unimodal at zero? Here unimodality at zero is convexity of the CDF to the left of zero and concavity to its right.

**Answer.** No. A counterexample is \(d(t)=t^2+2(t)_+\). It has \(d(0)=0\), \(d\ge0\), and \(d(t)-t^2\) is convex, so its strong convexity parameter can be taken to be 2. A sequence of smooth strongly convex approximations also eventually violates the claimed unimodality.

**Scope.** 按原题标准双侧布朗、全实轴、原点左斜率。显式 \(t^2+2(t)_+\) 的分布函数在正半轴上不凹；平滑强凸近似也继承严格违例。

## Slope, relative depths, symmetry

Write \(B_+(s)=B(s)\), \(B_-(s)=B(-s)\) for \(s\ge0\); these are independent standard Brownian motions. First take \(d_0(t)=t^2+|t|\). Let \(F\) be its GCM slope CDF. For real \(x\) define
\[
 M_+(x)=\inf_{s\ge0}\{ B_+(s)+s^2+s-xs\},\qquad
 M_-(x)=\inf_{s\ge0}\{ B_-(s)+s^2+s+xs\}.
\]
Both infima are attained almost surely, since \(B_\pm(s)=o(s^2)\) at infinity. They are independent and atomless. For atomlessness restrict to any fixed integer horizon. The law of Brownian motion translated by the displayed deterministic drift on that horizon is absolutely continuous with respect to Wiener measure by the Cameron–Martin theorem, since the drift vanishes at zero and its derivative is square integrable on the horizon. Brownian motion's minimum on a nonzero fixed horizon has no atoms by reflection. If the global minimum equals any prescribed value, it is attained before some finite integer horizon, so the probability is still zero. The infima are strictly negative almost surely because Brownian motion on a finite horizon has a strictly negative minimum almost surely, also after these translated laws.

The slope comparison therefore gives
\[
 F(x)=\Pr\{M_+(x)<M_-(x)\}.
\]
For completeness, for a given superlinear continuous sample function \(f\), set \(c(a)=\min_t(f(t)-at)\). The affine function of slope \(a\) and intercept \(c(a)\) is below its GCM \(H\), with equality at each minimizer of \(f(t)-at\). If all such minimizers at \(a=x\) lie strictly to the right of zero, then for small \(\epsilon>0\) all minimizers at \(x-\epsilon\) stay uniformly strictly positive by compactness and continuity. Evaluating \(f(t)-(x-\epsilon)t\) at such a minimizer gives \(c(x-\epsilon)>c(x)\). Hence \(H(0)>c(x)\); the secant to any positive point of contact with the line of slope \(x\) then gives \(H'_-(0)<x\). If all minimizing points are strictly negative use \(c(x+\epsilon)>c(x)\) and the secant from a negative contact point to zero to give \(H'_-(0)>x\). Here superlinearity provides both a uniform compact set for all nearby minimizing points and a finite GCM. Strict comparisons between the independent negative half-line minima ensure these two cases have total probability one. Finally the two Brownian halves are interchangeable, giving
\[
 F(-x)=1-F(x) \qquad(x\in\mathbb R).
\]

## Local uniform convergence of finite-horizon translations

For a positive integer \(n\), let \(E_n\) be the event that the minimum of \(B_+(s)+s^2+s\) on \([0,n]\) is strictly below the corresponding minimum on the minus side. With \(D_n=B_-(n)-B_+(n)\), put
\[
 R_n(z)=\exp(zD_n-n z^2),\qquad
 F_n(z)=\mathbb E[\mathbf 1_{E_n}R_n(z)]\qquad (z\in\mathbb C).
\]
Each \(F_n\) is entire, by Gaussian exponential domination on compact sets and differentiation under the expectation. For real \(x\), the Gaussian shift formula on the two independent Brownian halves says \(F_n(x)\) is the probability that the plus minimum with shift \(-xs\) on \([0,n]\) is below the minus minimum with shift \(+xs\) on \([0,n]\). The formula follows directly by tilting the Gaussian increments of both paths by the endpoint density \(R_n(x)\), first on cylinder events, then on the sigma field they generate.

For complex \(z\), the Gaussian exponential \(R_n(z)\) is still a martingale in the integer horizon, by the moment-generating formula for an independent centered real Gaussian increment of variance 2. Thus
\[
 F_{n+1}(z)-F_n(z)
 =\mathbb E[(\mathbf 1_{E_{n+1}}-\mathbf 1_{E_n})R_{n+1}(z)] .
\]
If the event indicator changes, at least one Brownian half has \(B_\pm(s)+s^2+s\le0\) at a time \(n\le s\le n+1\), since the old minimum on each half was at most 0. The reflection principle and a Gaussian tail bound give
\[
 \Pr(E_n\mathbin\triangle E_{n+1})
 \le 4\exp\!\left(-\frac{n^4}{2(n+1)}\right).
\]
The Gaussian exponential has second moment \(\mathbb E|R_T(z)|^2=\exp(2T|z|^2)\) at integer horizon \(T\). Cauchy–Schwarz bounds the corresponding difference of \(F_n\) for \(|z|\le L\) by
\[
 2\exp\left((n+1)L^2-\frac{n^4}{4(n+1)}\right).
\]
This bound is summable for every \(L\). Hence the entire functions have a locally uniform entire limit. For each real \(x\), both shifted minima are eventually attained on the finite horizon almost surely and are unequal almost surely. Thus \(F_n(x)\to F(x)\). In particular \(F\) is real analytic on the entire real line. It cannot be affine on any nonempty open interval: the identity theorem would make it affine everywhere, contrary to its limits 0 and 1 at the two infinities.

## A legal affine tilt

Adding \(t\) to the sample function adds the same affine function to its GCM and shifts the left slope by 1. Therefore the CDF under \(d_0(t)+t=t^2+2(t)_+\) is \(x\mapsto F(x-1)\). If it were concave on \(x>0\), \(F\) would be concave on \((-1,\infty)\). Reflection by \(F(-x)=1-F(x)\) would then make \(F\) convex on \((-\infty,1)\). Consequently \(F\) would be affine on \((-1,1)\), contradicting the previous section. This proves failure on the positive side alone.

The argument also gives smooth admissible drifts if desired. Put \(d_\eta(t)=t^2\) on \(t\le0\) and \(d_\eta(t)=t^2+2\int_0^t e^{-\eta/s}\,ds\) for \(t>0\). The added derivative is zero on the negative side, flat at zero, nonnegative and increasing on the positive side. Thus \(d_\eta\) is smooth, nonnegative, 2-strongly convex, and zero at zero. It converges locally uniformly to \(d_0(t)+t\) as \(\eta\downarrow0\). For fixed slope \(x\) all sample minimizing points for these drifts and the limiting drift lie in a common finite pathwise interval, since \(d_\eta(t)\ge t^2\). Their minima converge, and the limiting two independent half-line minima have no tie by the same finite-horizon absolute continuity argument. Therefore the CDFs converge at each real \(x\). Any strict concavity violation for the limit CDF on \((0,\infty)\) persists for all sufficiently small \(\eta\) by comparing its three witness points.

## Prior scope

The switch between slope and the two minima is the usual switching relation, also used in the source and in [Groeneboom–Wellner, *Computing Chernoff's Distribution*, §1](https://faculty.washington.edu/jonw/JAW-papers/jaw-groeneboom.jcgs.01.pdf). [Balabdaoui–Wellner, *Chernoff's density is log-concave*, Theorem 1](https://sites.stat.washington.edu/jaw/JAW-papers/jaw-balabdaoui.bj.14.pdf) treats the symmetric purely parabolic drift. Neither gives the analytic CDF of the symmetric kinked drift plus the admissible affine tilt above. The standard Wiener translation and the Brownian tail are prior, and the argument explicitly pays the extension past every finite horizon. The matching v3 and SSRN/author catalogues, journal-title search, and targeted theorem, GitHub/Lean and machine 2 V4 checks disclosed no same-contract counterexample. A bibliographic aggregator suggested a JASA record under the old title, but a matching publisher record and versioned formal text were not confirmed. The exact public question here is bound to the verified arXiv v3 and v2 formulations.
