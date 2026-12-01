# Positive V-state spectral-gap kernel on the full conjectured interval

[Research question card](../../../problems/graphs-and-geometry/positive-v-state-spectral-gap-kernel-on-the-full-conjectured-interval-b96e12c0-ab7.md)

## Original problem

For every real b in [3/10,1) and x>0, is Ψ_b(x)=φ1(x)+φ1(bx)−(b+b⁻¹)φ1,b(x) strictly positive? Here φ1,b(x)=∫_0^{2π} exp(−x sqrt(1+b²−2b cos η)) cos η dη, φ1=φ1,1.

All real b in the half-open interval, including 3/10; every real x>0. Same convolution pointwise kernel in Eq. (85).

[arXiv:2504.08143v1, p.25 §4.2 Remark 5 next to Figure 2; definition Eq. (85) pp.21–22; Eq. (64) and Lemma 4](https://arxiv.org/pdf/2504.08143v1#page=25)

## Result

For every $3/10\le b<1$ and every $x>0$, the kernel $\Psi_b(x)$ in (85) is strictly positive. Both real parameters range continuously, and the lower radius boundary is included.

## Proof and verification

**Scope.** For every \(3/10\le b<1\) and every \(x>0\), the kernel \(\Psi_b(x)\) in (85) is strictly positive. Both real parameters range continuously, and the lower radius boundary is included.

## Exact primary source and test

[Hmidi–L. Xue–Z. Xue, arXiv:2504.08143v1, p.25 §4.2, Remark 5 and Fig. 2](https://arxiv.org/pdf/2504.08143v1#page=25), equation (85), pp.21–22, with coefficients defined in (64). The authors ask for strict positivity over the exact decimal range \(b\in[0.3,1)\). Their Lemma 4 proves uniform positivity at \(b=1/2\), large \(x\) at each fixed \(b\), and negativity at small \(x,b\) outside the requested range. The first test is the signed first derivative at \(x=0\), allowing for possible effects of the cross-circle terms in the interior of the \(x\)-range.

The earlier Remark 6 flux identity (#11634 v4033) returns the exact summand \(\phi_1(x)-b\phi_{1,b}(x)\) as a positive integral over \(D_1\setminus D_b\). The other summand \(\phi_1(bx)-b^{-1}\phi_{1,b}(x)\) can change sign, so the joint comparison requires a new relation. The proof below closes the joint comparison by preserving a cancelled moment of all three contributions. The prior flux observation is a partial decomposition of the original expression and is not a prerequisite for the proof below.

## Common distance coordinate and moment cancellation

For \(a,c>0\), write
\[
 F_{a,c}(x)=\int_0^{2\pi}e^{-x\sqrt{a^2+c^2-2ac\cos\theta}}\cos\theta\,d\theta .
\]
Thus \(\Psi_b=F_{1,1}+F_{b,b}-(b+b^{-1})F_{1,b}\). Integration by parts in \(\theta\), then change of variable \(s=\sqrt{a^2+c^2-2ac\cos\theta}\) on \((0,\pi)\), give
\[
 \frac{F_{a,c}(x)}x=\int_0^\infty e^{-xs}\,D_{a,c}(s)\,ds,\qquad
 D_{a,c}(s)=\frac1{ac}\sqrt{((a+c)^2-s^2)(s^2-(a-c)^2)}
\]
on \([|a-c|,a+c]\) and \(D_{a,c}=0\) off this interval. Indeed the angular integration by parts first yields \(2ac\int_0^\pi e^{-xs}\sin^2\theta/s\,d\theta\); now \(ds=ac\sin\theta\,d\theta/s\) and \(2\sin\theta=\sqrt{((a+c)^2-s^2)(s^2-(a-c)^2)}/(ac)\). At \(a=c,\theta=0\) the formula follows by one-sided integration by parts, since the boundary term vanishes and \(\sin^2\theta/s\) is integrable.

Define \(D=D_{1,1}+D_{b,b}-(b+b^{-1})D_{1,b}\). It is continuous, supported on \([0,2]\), and
\[
 \int sD_{a,c}(s)\,ds
  =\frac1{2ac}\int_{(a-c)^2}^{(a+c)^2}
        \sqrt{((a+c)^2-y)(y-(a-c)^2)}\,dy
  =\pi ac,\qquad
 \int sD(s)\,ds=0.
\]
The evaluation uses the area of a semicircle of radius \(2ac\).

## Exactly one possible interval of negative density

Only \(l=(1-b)^2<y=s^2<L=(1+b)^2\) can give \(D(s)<0\). There set
\[
 U=b^4y(4-y),\qquad V=y(4b^2-y),\qquad W=(1+b^2)^2(L-y)(y-l).
\]
For \(y\le4b^2\) the inequality \(D(s)<0\) is equivalent to \(H(y)=W-U-V-2\sqrt{UV}>0\); for \(y\ge4b^2\) it is equivalent to \(H_+(y)=W-U>0\).

On the lower branch, put \(g(y)=\sqrt{(4-y)(4b^2-y)}\), so \(\sqrt{UV}=b^2 y g(y)\). There \(g'\le -1\) by the arithmetic–geometric mean inequality on its two factors, and \(g''=-(4-4b^2)^2/(4g^3)\le0\). Thus
\[
 H''(y)=-4b^2-2b^2(2g'(y)+yg''(y))\ge0.
\]
If the lower branch intersects the cross support, then \(H(l)<0\), since \(W(l)=0\) and \(U(l)>0\). Convexity implies its positive set is either empty or an interval reaching the upper end \(4b^2\) and having positive value there. On the upper branch \(H_+''=-2(1+2b^2)<0\), so its positive set is an interval. The two values agree at \(4b^2\) when that point belongs to the cross support, so any two nonempty positive pieces glue if a lower piece exists. Here \(4b^2<L\) since \(b<1\); if \(4b^2\le l\) there is only the upper piece. Also \(H_+(L)<0\). Therefore the open set where \(D<0\) is empty or one interval \((u,v)\) with \(0<u<v<2\).

## The total density mass is positive for \(b\ge3/10\)

Let
\[
 J(b)=\int_0^\pi\frac{\sin^2\theta}{\sqrt{1+b^2-2b\cos\theta}}\,d\theta,\qquad
 P(b)=\int D(s)\,ds=\frac83(1+b)-2(1+b^2)J(b).
\]
The equality follows by putting \(x=0\) in the angular integration-by-parts formula for \(F_{a,c}(x)/x\); the same-radius integral evaluates by \(\sin\theta=2\sin(\theta/2)\cos(\theta/2)\). Expand the two factors \((1-be^{\pm i\theta})^{-1/2}\) for \(0<b<1\). The expansion converges absolutely and uniformly for each fixed \(b\), and \(\sin^2\theta=(1-\cos 2\theta)/2\) selects the zeroth and second Fourier coefficients. With \(a_n=\binom{2n}{n}/4^n\), this gives
\[
 J(b)=\frac\pi2\left(1+\sum_{n\ge1}(a_n^2-a_{n-1}a_{n+1})b^{2n}\right).
\]
The ratios \(a_n/a_{n-1}=(2n-1)/(2n)\) strictly increase, so all displayed nonconstant coefficients are strictly negative. Therefore \(J(b)\le\pi/2\). Moreover, the expansion of \(P(b)\) has strictly positive coefficients at every degree \(2n\ge4\), since the coefficient from \(-(1+b^2)J(b)\) comes from two negative coefficients of \(J\). Thus \(P'''(b)>0\) on \((0,1)\).

At the right endpoint, \(J(1)=4/3\) by elementary integration and \(J'(1)=-J(1)/2=-2/3\). To justify differentiation up to that endpoint, write \(s_b^2=(1-b)^2+2b(1-\cos\theta)\) and use
\[
 \sin^2\theta\,|\partial_b s_b^{-1}|
 \le\sin^2\theta/s_b^2\le (1+\cos\theta)/(2b)
\]
for \(b\) near 1. The first bound follows from \(|b-\cos\theta|\le s_b\). At \(b=1\), \(1-\cos\theta=s_1^2/2\), giving the derivative. Hence \(P(1)=P'(1)=0\). At \(a=3/10\),
\[
 P(a)\ge 52/15-(109/100)\pi>0
\]
by \(\pi<22/7\). For \(a<b<1\), Hermite interpolation at the simple node \(a\) and double node \(1\) gives
\[
 P(b)=P(a)\frac{(1-b)^2}{(1-a)^2}+\frac{P'''(\xi)}{6}(b-a)(b-1)^2
\]
for some \(\xi\in(a,1)\). This remains valid with only \(C^1\) at 1 and \(C^3\) inside, by applying Rolle's theorem successively to the interpolation residual adjusted to vanish at \(b\), using the first derivative zero at 1. Both terms are positive, proving the requested mass sign.

## Return to the original kernel

Fix \(x>0\) and suppose \(D<0\) on the nonempty interval \((u,v)\). Let \(A+Bs\) be the line interpolating \(e^{-xs}\) at \(u,v\). Strict convexity of the exponential puts its graph below the secant between \(u\) and \(v\) and above the extended secant outside the interval. Since the line has negative slope, its intercept is \(A=e^{-xu}-Bu>0\). Therefore
\[
 \frac{\Psi_b(x)}x=\int e^{-xs}D(s)\,ds
 \ \ge\ \int (A+Bs)D(s)\,ds=A P(b)>0.
\]
If the negative interval is empty, the same strict conclusion follows because \(D\ge0\) and has positive total mass. This returns to every \(b,x\) in the original conjecture.

## Prior coverage and reusable criterion

The journal record is [Calc. Var. PDE 65 (2026), article 137](https://link.springer.com/article/10.1007/s00526-026-03295-4). The publisher PDF was subscription-restricted during the check. The author BNU publication listing and Zhilong Xue's academic CV point to the same article. Checked exact arXiv ID, title, Remark 5, Fig. 2, spectral collision/discriminant and equivalent exponential-kernel sign in journal/author searches, public preprints and exact-ID searches scoped to MathDB, clawrXiv, Hexagon, GitHub and Lean. The related [Unified theory](https://arxiv.org/abs/2312.02874) studies same-circle coefficients, and [Wang–Xu–Zhou](https://journal.hep.com.cn/pmj/EN/10.1007/s42543-026-00128-3) handles Euler degenerate bifurcation. No same-range solution found in accessed texts. A cold review should check any accessible final full text separately. The author's p.24 proof already uses the corresponding valence at \(b=1/2\), without returning the full radius interval.

Reusable criterion: for a compact signed radial density with one negative interval, positive mass, and zero first moment, every positive strictly decreasing convex multiplier has positive integral by its secant intercept. The exact first-moment cancellation here uses the original coefficients \(1,1,-(b+b^{-1})\); testing individual integrals or dropping one term discards that cancellation. The transformation makes no claim about finite-mode discriminants in Remark 4 or perturbations by a nonconvolution term.
