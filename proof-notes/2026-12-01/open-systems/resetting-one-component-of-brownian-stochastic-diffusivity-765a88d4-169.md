# Resetting one component of Brownian stochastic diffusivity

[Research question card](../../../problems/open-systems/resetting-one-component-of-brownian-stochastic-diffusivity-765a88d4-169.md)

## Original problem

How does the stochastic-diffusivity Brownian process change when its Poisson events reset only the position or only the diffusion coefficient instead of resetting both?

Original shared scalar diffusivity D=omega^2 with omega a Brownian driver between reset times, independent positional Brownian motions, original common positive Poisson rate, retained component uninterrupted, zero initial and reset values, all spatial d.

[§7 pp.17–18 opening open sentence, with original Eqs. (2),(3),(35),(36)](https://arxiv.org/pdf/2205.00549#page=18)

## Result

Every spatial dimension $d\ge1$, rate $r>0$, and $\Lambda>0$. Use the original $D_t=\omega_t^2$, with $\omega$ a scalar Brownian motion of variance rate $2\Lambda^2$ between resets and $dX_t=\sqrt{2}\,|\omega_t|\,dB_t$. The spatial components share the same $\omega$; $B$, the Brownian driver of $\omega$, and the Poisson clock are independent. The initial and reset values are zero, as in the source. A reset acts on exactly the named component and leaves the other component on its existing path. Fixed finite initial values give the same long-time limits for the position, with the finite-time formulas below specialized to the original zero initialization.

## Proof and verification

In the process of Santra, Basu and Sabhapandit, neither single-component protocol produces a stationary position law. Both give exactly the same mean-square displacement for all times, yet their diffusive-scale distributions differ. Resetting only position preserves a random scale and gives a non-Gaussian mixture with stretched-exponential tails. Resetting only diffusivity gives a Brownian functional limit. Exact finite-time joint transforms identify both protocols. [Santra, Basu and Sabhapandit, §7 pp. 17–18, Eqs. (2), (3), (35), (36)](https://arxiv.org/pdf/2205.00549#page=18)

**Scope.** Every spatial dimension \(d\ge1\), rate \(r>0\), and \(\Lambda>0\). Use the original \(D_t=\omega_t^2\), with \(\omega\) a scalar Brownian motion of variance rate \(2\Lambda^2\) between resets and \(dX_t=\sqrt{2}\,|\omega_t|\,dB_t\). The spatial components share the same \(\omega\); \(B\), the Brownian driver of \(\omega\), and the Poisson clock are independent. The initial and reset values are zero, as in the source. A reset acts on exactly the named component and leaves the other component on its existing path. Fixed finite initial values give the same long-time limits for the position, with the finite-time formulas below specialized to the original zero initialization.

## 1. One finite-time kernel for both laws

Write \(q=|k|\) for the modulus of a spatial Fourier vector, and use \(\xi\) for the Fourier variable of \(\omega\). Given the diffusivity path, each unreset position increment is a centered Gaussian of covariance \(2\int\omega_s^2\,ds\) times the identity. For a single free diffusivity interval of length \(a\) starting at \(\omega=x\), the conditional transform is
$$
\begin{split}
G(a,x;q,\xi)
&=\mathbb E_x\!\left[\exp\left(-q^2\int_0^a\omega_s^2\,ds+i\xi\omega_a\right)\right]\\
&=\frac{\exp\left[-\frac{q}{2\Lambda}x^2\tanh c
       +i\xi x\,\operatorname{sech}c
       -\frac{\Lambda\xi^2}{2q}\tanh c\right]}{\sqrt{\cosh c}},
\qquad c=2\Lambda qa .
\end{split} \tag{1}
$$
At \(q=0\) the continuous limit is \(\exp(i\xi x-\Lambda^2a\xi^2)\). To verify (1), insert \(A(a)e^{-b(a)x^2+i d(a)x-e(a)}\) in \(\partial_a G=\Lambda^2\partial_x^2G-q^2x^2G\), with \(G(0,x)=e^{i\xi x}\). Then \(b'=q^2-4\Lambda^2b^2\), \(d'=-4\Lambda^2bd\), \(e'=\Lambda^2d^2\), and \(A'/A=-2\Lambda^2b\). These equations give the displayed formula. The bounded solution represents the expectation by applying Itô's formula stopped on bounded \(\omega\)-intervals, then sending the stop to infinity. At \(x=\xi=0\) it recovers the free position transform in the paper. [Original Eq. (14)](https://arxiv.org/pdf/2205.00549#page=5)

**Position only.** Let \(A_t\) be the true age since the last Poisson reset, with \(A_t=t\) on the no-reset event. It has law \(r e^{-ra}\,da\) on \((0,t)\), plus mass \(e^{-rt}\) at \(t\), and is independent of the entire unreset diffusivity Brownian motion. Given \(A_t=a\), the initial diffusivity driver of the last interval is \(U\sim N(0,2\Lambda^2(t-a))\), and the surviving position increments are exactly those over that interval. Hence the exact joint transform \(\Phi_{\rm P}(t;k,\xi)=\mathbb E e^{ik\cdot X_t+i\xi\omega_t}\) is
$$
\Phi_{\rm P}(t;k,\xi)=e^{-rt}G(t,0;q,\xi)
+\int_0^t r e^{-ra}\,\mathbb E_{U\sim N(0,2\Lambda^2(t-a))}G(a,U;q,\xi)\,da .
\tag{2}
$$
In particular the integrand after the factor \(r e^{-ra}\) for the position marginal is
$$
\left[\cosh(2\Lambda qa)\big(1+2\Lambda q(t-a)\tanh(2\Lambda qa)\big)\right]^{-1/2}.
\tag{3}
$$

**Diffusivity only.** At the first reset the future diffusivity driver starts at zero. Although the position stays where it is, the future position *increment*, jointly with the future diffusivity, is independent of the pre-reset interval and has the zero-start law. Thus
$$
\Phi_{\rm D}(t;k,\xi)=e^{-rt}G(t,0;q,\xi)
+\int_0^t r e^{-ra}G(a,0;q,0)\Phi_{\rm D}(t-a;k,\xi)\,da .
$$
For \(H(z;q,\xi)=\int_0^\infty e^{-za}G(a,0;q,\xi)\,da\), the exact Laplace–Fourier transform is
$$
\int_0^\infty e^{-st}\Phi_{\rm D}(t;k,\xi)\,dt
=\frac{H(s+r;q,\xi)}{1-rH(s+r;q,0)},\qquad s>0 .
\tag{4}
$$
The denominator is positive because \(0<G(a,0;q,0)\le1\) and \(r/(s+r)<1\). The order of conditioning in (2) versus (4) reflects the actual different clocks in the spatial stochastic integrals.

## 2. The position-only scale stays random

Since \(A_t\) is tight and independent of the diffusivity driver, the last interval sees a nearly constant normalized \(\omega\). More precisely,
$$
\left(\frac1t\int_{t-A_t}^t\omega_s^2\,ds,\ \frac{\omega_t}{\sqrt t}\right)
 \ \Longrightarrow\ (2\Lambda^2 A Z^2,\ \sqrt{2}\Lambda Z),
\tag{5}
$$
where \(A\sim\operatorname{Exp}(r)\) and \(Z\) is standard normal independently. For any fixed \(M\), the Brownian increment supremum \(\sup_{0\le b\le M}|\omega_{t-b}-\omega_t|/\sqrt t\) tends to zero in probability by reversed Brownian increments. The normalized \(\omega_t\) has its fixed Gaussian law, and \(\Pr(A_t>M)\le e^{-rM}\). These facts bound the difference between the first clock in (5) and \(A_t\omega_t^2/t\) and give the limit. Equivalently, inserting \(q/\sqrt{t}\) in (3) and using bounded convergence gives its position characteristic function.

With an independent \(d\)-dimensional standard normal \(G_d\), the joint limit is therefore
$$
\left(\frac{X_t}{\sqrt t},\ \frac{\omega_t}{\sqrt t}\right)
\ \Longrightarrow\
\big(2\Lambda |Z|\sqrt A\,G_d,\ \sqrt{2}\Lambda Z\big).
\tag{6}
$$
For the position the limiting characteristic function at \(k\) equals
\(\mathbb E_Z[(1+2\Lambda^2|k|^2 Z^2/r)^{-1}]\). Its coordinate kurtosis is \(18\) because
\(3\mathbb E[A^2]\mathbb E[Z^4]/(\mathbb E A)^2=18\). Finite-time rescaled moments converge as well: conditional on \(A_t\), Jensen's inequality and the uniform Gaussian moment bounds on \(\omega_s/\sqrt{t}\), \(0\le s\le t\), give \(\mathbb E[(t^{-1}\int_{t-A_t}^t\omega_s^2ds)^p]\le C_p\mathbb E A_t^p\) for each \(p\ge1\).

If \(V=2\Lambda|Z|\sqrt A\,\|G_d\|\) is the limiting radius, its exact logarithmic tail is
$$
\log\Pr(V>R)\sim-\frac32\left(\frac{\sqrt r}{\sqrt2\Lambda}R\right)^{2/3}.
\tag{7}
$$
Indeed \(Z^2,\ 2rA,\ \|G_d\|^2\) are independent gamma variables with common scale two. For their product to exceed \(b^3\), their sum must exceed \(3b\); conversely all three can exceed \(b\). The upper sum and the three lower tails have the identical exponent \(-3b/2\), giving (7).

The diffusive normalization has a distinct path behavior under this protocol. For distinct fixed \(s_i>0\), let \(W\) be a standard one-dimensional Brownian motion and let \((A_i,G_i)\) be independent copies of \((A,G_d)\), independently of \(W\). Then
$$
\big(t^{-1/2}X(ts_i)\big)_i
\ \Longrightarrow\ \big(2\Lambda|W_{s_i}|\sqrt{A_i}\,G_i\big)_i .
\tag{8}
$$
For bounded ages the backward Poisson windows at the distinct \(ts_i\) are disjoint for large \(t\), giving independent exponential age limits. Conditional on the clock and diffusivity, the position increments over those windows are independent, and the uniform approximation used in (5) applies to each. The scaled Brownian vector \(\omega_{ts_i}/\sqrt t\) has the fixed joint law of \(\sqrt2\Lambda W_{s_i}\). This proves (8) and also gives a direct test against confusing a diffusive width with a Brownian functional limit. On any compact interval of strictly positive macroscopic times there is no tightness in the càdlàg \(J_1\) topology. Otherwise a subsequential càdlàg limit would have (8) at its deterministic continuity times. Choose such a time \(s\) and a decreasing sequence of such times \(s_j\to s\). The two-time differences converge in law, as \(j\to\infty\) in (8), to \(2\Lambda |W_s|(\sqrt{A_1}G_1-\sqrt{A_2}G_2)\), a nondegenerate variable. Right continuity of the alleged limit requires convergence to zero in probability.

## 3. Diffusivity-only resets homogenize the long clock

Let \(C_t=\int_0^t\omega_s^2\,ds\). For complete successive diffusivity intervals let \(E_i\sim\operatorname{Exp}(r)\) be the duration and \(R_i=\int_0^{E_i}\omega_{i,s}^2\,ds\) the reward, with independent zero-start Brownian drivers on the intervals. The pairs \((E_i,R_i)\) are iid, with
$$
\mathbb E E_i=\frac1r,\qquad
\mathbb E[R_i\mid E_i]=\Lambda^2 E_i^2,\qquad
\mathbb E R_i=\frac{2\Lambda^2}{r^2}.
$$
The strong law for their cumulative sums gives \(C_t/t\to 2\Lambda^2/r\) almost surely. The unfinished reward is bounded by \(R_{N_t+1}\), where \(N_t\) counts completed intervals; \(R_j/j\to0\) almost surely by summability of tails at linear thresholds from finite mean, and \(N_t/t\to r\). The clock convergence is uniform after macroscopic time rescaling on every compact interval, using monotonicity and continuity of the deterministic limit. Conditional on \(\omega\) and the clock, the whole position path has the law of an independent Brownian path evaluated at \(2C_t\). Brownian scaling and the uniform clock convergence thus give
$$
\big(t^{-1/2}X(ts)\big)_{s\ge0}\ \Longrightarrow\
\big((2\Lambda/\sqrt r)\,B_s\big)_{s\ge0}
\quad\text{locally in the continuous-path topology}.
\tag{9}
$$
The unscaled \(\omega_t\) itself tends to a centered Laplace law of scale \(\Lambda/\sqrt r\): conditional on the age, it is \(N(0,2\Lambda^2A_t)\) and \(A_t\Rightarrow A\). The diffusivity is consequently stationary in the limit even though the position keeps broadening. The limiting \(\omega_t\) and \(X_t/\sqrt t\) are independent since the conditional spatial characteristic function converges in probability to a deterministic value, bounded by one. Uniform bounds on all positive moments of \(C_t/t\) follow from Jensen and the Gaussian age mixture for \(\omega_s\). Thus the rescaled coordinate kurtosis tends to the Gaussian value \(3\).

## 4. Identical mean-square displacement and different broadening

For a single coordinate, positional-only resets leave the following variance:
$$
2\int_0^t \mathbb E[\omega_s^2]\Pr(\text{no reset in }(s,t])\,ds
=4\Lambda^2\int_0^t s e^{-r(t-s)}\,ds .
$$
Diffusivity-only resets give \(\mathbb E\omega_s^2=(2\Lambda^2/r)(1-e^{-rs})\) and retain every spatial increment. Their variance is \(2\int_0^t\mathbb E\omega_s^2\,ds\). The two expressions coincide exactly,
$$
\operatorname{Var}(X_t^{(j)})=4\Lambda^2\left(\frac{t}{r}-\frac{1-e^{-rt}}{r^2}\right)
\quad\text{in both protocols}. \tag{10}
$$
Cross-coordinate covariances vanish by the independent positional drivers, while the common scale of (6) induces dependence beyond covariance.

In both cases the position limit divided by \(\sqrt t\) has a density and has no atom at zero. Every fixed bounded spatial window therefore has probability tending to zero. In fact the diffusive-scale marginal converges in total variation: for a point \(y\ne0\) the Gaussian mixture density evaluated at \(y\) is a bounded continuous test of its positive scalar variance, extended by zero at zero, and the mixing variances converge in law. Pointwise convergence away from zero and unit mass imply total variation convergence by Scheffé's lemma. The result excludes a normalized position stationary law and the stationary core of the joint-reset protocol. Starting from another finite initial state does not change this conclusion: \(X_0\) is killed by the first position reset or contributes an asymptotically negligible displacement, and \(\omega_0/\sqrt{t}\to0\) in (5) or the first diffusivity reset starts the same regenerative clock. These arguments also give escape for an arbitrary proper distribution of the initial pair by conditioning.

## Prior scope

The published source treats full resetting of both components and gives the free zero-start transform inherited in (1). Earlier nonrenewal resetting of scaled Brownian motion instead uses a prescribed deterministic time-dependent diffusivity, and cannot supply the retained Gaussian scale in (6). The three-protocol comparison for an active Brownian particle resets its orientation, with a bounded propulsion and a different free observable. These are related conditioning constructions under different dynamics. [Santra–Basu–Sabhapandit VoR](https://doi.org/10.1088/1751-8121/ac8dcc), [Bodrova–Chechkin–Sokolov](https://arxiv.org/abs/1812.05664), [Kumar–Sadekar–Basu](https://arxiv.org/abs/2008.03294)
