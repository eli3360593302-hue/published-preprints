# Noisy point return above one dimension and the small-home limit

[Research question card](../../../problems/open-systems/noisy-point-return-above-one-dimension-and-the-small-home-limit-db4a0f4b-ce0.md)

## Original problem

Analyze the literal higher-dimensional version of the bounded, competing-absorber search with stochastic trapping return stopped at exact home, and decide whether it has a finite-mean, finite-work analog. Quantify the genuine small capture-radius approximation when the literal point is impossible.

Any bounded exploration domain Ω in R^n (n≥2) with usual Brownian first-exit detection, a fixed interior home, positive exploration resetting rate, and active return diffusion on all of R^n independent of exploration with absorption disabled. Point-return trap is radial and monotone attractive as in the original radial extension. Keep switch work with both on/off phases and do not substitute deterministic return.

[Chen–Tang–Li arXiv:2611.23790v1 §VII final paragraph explicitly proposes higher-dimensional search geometries; §II lines 59–77 specify full-space noisy return stopped at point home, §V Eqs. (37)–(39) specify switch work.](https://arxiv.org/html/2611.23790v1#S7)

## Result

**Result.** With a finite trap minimum, the noisy return never reaches an exact point. The global search completes with precisely its first-cycle target probability and has infinite mean. Allowing an attractive singular trap that makes the point accessible cannot give a finite switching-work implementation, because the switch-off at the point has infinite work. For a continuous finite trap at the origin with finite radial speed mass, capture at radius $\epsilon>0$ and a separate center correction repairs finiteness and gives a sharp divergence in the limit. The mean search time grows as the mean number of full restarts times
$
 \frac{Z_V}{d}
 \begin{cases}
 \log(1/\epsilon),&n=2,\\
 \epsilon^{2-n}/(n-2),&n\ge3,
 \end{cases}
 \qquad Z_V=\int_0^\infty y^{n-1}e^{-V(y)/d}\,dy,
 \tag{1}
$
where $V(0)=0$ for this normalization. The mean trap switching work has a finite limit. For the family of positive linear radial traps, the divergence also holds when the strengths are tuned to hold the mean trap switching work exactly at any prescribed positive value.

## Proof and verification

**Source and scope.** Chen, Tang and Li [arXiv:2611.23790v1 §VII](https://arxiv.org/html/2611.23790v1#S7) explicitly name higher-dimensional search geometries. Keep the distinctive rules in §II and Eqs. (37)–(39): exploration absorbs at the targets, the active return stage takes place on the whole space with target absorption disabled, and it continues until the **exact** home point is reached. In the extension studied here \(n\ge2\), exploration is Brownian motion with diffusion coefficient \(D>0\) in any bounded open domain \(\Omega\subset\mathbb R^n\), starting at an interior home \(o\). Measurable portions of the exit boundary can mark different targets. The exploration clock has a positive reset rate \(r\). The return noise has coefficient \(d>0\) and the trap is \(V(|x-o|)\), with \(V\in C^2((0,\infty))\) increasing. We use the original switching work of the potential. In particular the term for switching the trap off is still included if the potential is singular or if the return is stopped early.

**Result.** With a finite trap minimum, the noisy return never reaches an exact point. The global search completes with precisely its first-cycle target probability and has infinite mean. Allowing an attractive singular trap that makes the point accessible cannot give a finite switching-work implementation, because the switch-off at the point has infinite work. For a continuous finite trap at the origin with finite radial speed mass, capture at radius \(\epsilon>0\) and a separate center correction repairs finiteness and gives a sharp divergence in the limit. The mean search time grows as the mean number of full restarts times
$
 \frac{Z_V}{d}
 \begin{cases}
 \log(1/\epsilon),&n=2,\\
 \epsilon^{2-n}/(n-2),&n\ge3,
 \end{cases}
 \qquad Z_V=\int_0^\infty y^{n-1}e^{-V(y)/d}\,dy,
 \tag{1}
$
where \(V(0)=0\) for this normalization. The mean trap switching work has a finite limit. For the family of positive linear radial traps, the divergence also holds when the strengths are tuned to hold the mean trap switching work exactly at any prescribed positive value.

## 1. Exact noisy point home

Translate \(o\) to zero. The return SDE away from zero has drift \(-V'(|X|)X/|X|\) and covariance rate \(2dI\). Its radius has generator
$
 \mathcal L f(y)=d f''(y)
       +\left(\frac{(n-1)d}{y}-V'(y)\right)f'(y),\qquad y>0 .
 \tag{2}
$
Thus the derivative of the scale function is \(1/\omega(y)\), where
\(\omega(y)=y^{n-1}e^{-V(y)/d}\). On \((\delta,M)\) the probability from \(z\) of hitting \(\delta\) before \(M\) is
$
 \mathbb P_z(H_\delta<H_M)
 =\frac{\int_z^M \omega(y)^{-1}dy}{\int_\delta^M \omega(y)^{-1}dy}
 \qquad(0<\delta<z<M).
 \tag{3}
$
This follows by integrating \((\omega f')'=0\) and stopping the bounded scale function at the two regular levels. For \(n\ge2\) and \(\inf_{(0,z]}V>-\infty\), the denominator diverges as \(\delta\downarrow0\). Therefore a hit of zero before \(M\) has probability zero. The process has no explosion to infinity: while above any fixed \(\delta>0\), its upward drift is bounded by \((n-1)d/\delta\), and a path approaching infinity in finite time would eventually stay above \(\delta\). Taking a union over \(M\to\infty\) rules out a finite first hit of zero from any \(z>0\).

Write \(\tau\) for exploration first exit without interruption and \(p_r=\mathbb E_o e^{-r\tau}\). Here \(0<p_r<1\): Brownian motion exits the bounded domain almost surely and its first exit from a strictly interior starting point is positive almost surely. At a reset before exit the position has a density and so the interrupted particle starts return away from home almost surely. On this event the original rule never begins another exploration, which makes the total first-passage time infinite with probability \(1-p_r\). On the complementary event it is the first-cycle exit time. In particular, its transform restricted to finite completion and marked target \(j\) is exactly \(\mathbb E_o[e^{-(s+r)\tau}\mathbf 1_{\{J=j\}}]\), for \(s\ge0\).

The missing finite-mean point return cannot be restored in this potential class at finite switching work by making the attraction singular. If the return point is accessible, (3) forces \(V(y)\to-\infty\) as \(y\downarrow0\), since \(V\) is increasing. At each completed singular return the original off-switch work \(0-V(0)\) is then \(+\infty\), while the on-switch at the nonzero exploration position is finite. A finite shift of the potential changes both marks by opposite finite amounts and does not change this conclusion. If the global experiment with such a singular trap has finite mean time, it must complete each return almost surely on the positive-probability interrupted event. Its expected switching work is then infinite.

There are genuinely accessible singular traps, so the work obstruction is separate from point polarity. For example \(V(y)=c\log y+\lambda y^2\), \(\lambda>0\), and \(n-2<c/d<n\) give integrable scale density and speed density near zero. At infinity the speed density is integrable. The mean first hit is finite by the decreasing-radius limit of (4) below and the near-origin integrability just checked. In this accessible case the off-switch still diverges. For the same potential with \(c/d\le n-2\), the scale density is nonintegrable at zero, including equality, so the exact point is polar by (3).

## 2. Small capture radius with a separate final center correction

Assume \(V\) extends continuously to zero, \(V(0)=0\), and \(Z_V<\infty\). Stop the stochastic return on the closed ball of radius \(\epsilon\), and switch off the trap there. If a reset starts inside the ball, omit that stochastic return and its switches. Bring the particle exactly to the center afterward, for example by turning off thermal noise and moving at fixed deterministic speed \(v_0>0\) along the radius, with both target detection and the exploration clock still disabled. That final device has time at most \(\epsilon/v_0\) per reset. Here we price only the potential's switching work. If a chosen center correction has a separate charge per reset tending uniformly to zero, it contributes a vanishing amount to the mean total work as well. The corrected process again starts every exploration exactly at \(o\).

For a return started at radius \(z>\epsilon\), its exact mean to the ball is
$
 \mu_\epsilon(z)=\frac1d\int_\epsilon^z
       \frac{\int_y^\infty\omega(v)\,dv}{\omega(y)}\,dy.
 \tag{4}
$
Use \(\mu_\epsilon(z)=0\) for \(z\le\epsilon\). To check (4), the indicated function solves \(d(\omega\mu')'/\omega=-1\) with boundary value zero at \(\epsilon\). Stop at \(\epsilon,M\). The endpoint term is
\(\mu_\epsilon(M)\int_\epsilon^z 1/\omega\,/\,\int_\epsilon^M 1/\omega\)
by (3). Since \(\omega\) is integrable at infinity, \(\int_\epsilon^M 1/\omega\to\infty\) by Cauchy–Schwarz. The ratio of \(\mu_\epsilon(M)\) to this integral is the weighted average of \(d^{-1}\int_y^\infty\omega\), which tends to zero as \(y\to\infty\). Thus the endpoint term vanishes and monotone convergence proves (4) and the almost-sure finite ball return. The same proof applies to the positive-radius stops in the singular example in §1. Its inner integral is bounded and \(\omega^{-1}\) is integrable at zero, so \(H_*=\lim_{\epsilon\downarrow0}H_\epsilon\) has finite expectation. For any fixed \(\eta>0\) and \(\epsilon<\eta\), the probability of an excursion to \(\eta\) between \(H_\epsilon\) and \(H_*\) is \(\int_0^\epsilon\omega^{-1}/\int_0^\eta\omega^{-1}\), by strong Markov at \(H_\epsilon\), (3), and a lower level tending to zero. This ratio vanishes, so excursions to \(\eta\) cannot occur arbitrarily close to \(H_*\). Applying this at a countable sequence \(\eta\downarrow0\) proves that the position converges continuously to zero at \(H_*\).

In the regular case the integrand in (4), including \(1/d\), is asymptotic to \((Z_V/d)y^{1-n}\) as \(y\downarrow0\). The integral up to each fixed \(z>0\) therefore has the leading equivalent in (1). Moreover for \(z\le R_0\) fixed, its ratio to the diverging expression in (1) is bounded uniformly over all \(z,\epsilon\) with \(\epsilon\) small, by monotonicity in \(z\) and the asymptotic at \(R_0\).

Let \(G_r(o,x)\,dx\) be the killed Brownian exploration resolvent measure. The unconditional interrupted-position measure is \(rG_r(o,x)dx\), of mass \(1-p_r\). Regeneration makes \(K_r=(1-p_r)/p_r\) the mean number of resets. Thus mean physical time in the corrected experiment is
$
 \mathbb E T_\epsilon =
   \frac{1-p_r}{r p_r}
    +\frac r{p_r}\int_\Omega G_r(o,x)\mu_\epsilon(|x-o|)\,dx
    +O(K_r\epsilon/v_0),
 \tag{5}
$
where the last term is nonnegative. The bounded domain makes the uniformity following (4) applicable, and the interruption law assigns zero mass to \(o\). Dominated convergence gives \(K_r\) times the equivalent in (1). The exact trap work and its limit are
$
 \begin{aligned}
 \mathbb E W_\epsilon^{\rm trap}
  &=\frac r{p_r}\int_\Omega G_r(o,x)
        [V(|x-o|)-V(\min(|x-o|,\epsilon))]\,dx,\\
 &\longrightarrow\frac r{p_r}\int_\Omega G_r(o,x)V(|x-o|)\,dx.
 \end{aligned} \tag{6}
$
Both the switch at the actual interrupted position and the switch at the capture radius appear in (6).

Finally for \(V(y)=a_\epsilon y\), prescribe \(\mathbb E W_\epsilon^{\rm trap}=w>0\). By (6), \(a_\epsilon=w p_r/[r\int G_r(o,x)(|x-o|-\epsilon)_+dx]\) for all sufficiently small \(\epsilon>0\), and \(a_\epsilon\to a_0\in(0,\infty)\). Equations (4)–(5) keep the same asymptotic with \(Z_{a_0 y}=\Gamma(n)(d/a_0)^n\). Indeed the strength stays in a compact positive interval, the radial speed integrals converge by a common exponential majorant, and the near-zero estimate of the integrand used above is uniform on that interval. This gives the divergence at identical mean switching work, even though precise center return remains part of the corrected protocol.

## Antecedents and reused step

[Bodrova–Sokolov, PRE 102 032129 (2020)](https://arxiv.org/abs/2002.11753) already treat higher dimensions with a deterministic constant-speed return. [Martin–Behn–Germano, PRE 83 051115 (2011)](https://journals.aps.org/pre/abstract/10.1103/PhysRevE.83.051115) give the classical Bessel-type radial boundary classification. Neither is the noisy two-phase point-return protocol with switching-work accounting above. The radial scale and capacity mechanism is inherited. The consequences (1), (5) and (6) restore the global exploration search, actual restart count and true on/off work, including the exact-work limit and the resource obstruction for any attractive singular point-return repair. Equation (4) reuses the one-dimensional stopping argument from #27561 Eq. (4). The factor \(y^{n-1}\) in the radial speed makes the new point boundary singular and cannot be dropped. This is the higher-dimensional extension of the source's specified radial noisy return; a different thermal process or other return controls would form a different physical model.
