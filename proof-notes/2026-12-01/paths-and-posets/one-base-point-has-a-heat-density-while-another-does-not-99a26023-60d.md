# One base point has a heat density while another does not

[Research question card](../../../problems/paths-and-posets/one-base-point-has-a-heat-density-while-another-does-not-99a26023-60d.md)

## Original problem

Does there exist a complete Riemannian manifold (M,g) with μ(M)=+∞ that does not have the L∞-Liouville property (that is, M admits a nonconstant bounded harmonic function), a measurable set E⊂M, and distinct points p,q∈M such that, for any R>0, the limit θ_E(p):=lim_{s→0+} ∫_{E\B_R(p)} K_s(x,p)dμ(x) exists, whereas θ_E(q):=lim_{s→0+} ∫_{E\B_R(q)} K_s(x,q)dμ(x) does not exist, where K_s(x,y):=|Γ(-s/2)|^{-1}∫_0^∞H_M(x,y,t)t^{-1-s/2}dt and H_M is the minimal heat kernel of (M,g)? This would contrast with the proved L∞-Liouville case, in which existence at one point forces existence at every point with the same value.

Source proves: under the L^infty-Liouville property, existence at one point implies existence everywhere with the same value.

[Appendix 7.1 'On the existence/nonexistence of theta_E at different points' (also Section 5.2)](https://arxiv.org/abs/2306.11590v5)

## Result

This answers the existence question of [Michele Caselli and Luca Gennaioli, arXiv:2306.11590v5, Lemma 5.3 and §7.1](https://arxiv.org/html/2306.11590v5#S7.SS1), There is a connected, geodesically and stochastically complete smooth surface of infinite volume, a single Borel set $E$, and distinct points $p,q$ on it such that for every fixed $R>0$, the original cutoff heat density tends to $1/2$ at $p$, while at $q$ it has subsequences tending to $1/4$ and $3/4$. The surface has nonconstant bounded harmonic functions. In fact the limit is $1/2$ at the entire central circle and fails at every other point.

## Proof and verification

**Original and scope.** This answers the existence question of [Michele Caselli and Luca Gennaioli, arXiv:2306.11590v5, Lemma 5.3 and §7.1](https://arxiv.org/html/2306.11590v5#S7.SS1). There is a connected, geodesically and stochastically complete smooth surface of infinite volume, a single Borel set $E$, and distinct points $p,q$ on it such that for every fixed $R>0$, the original cutoff heat density tends to $1/2$ at $p$, while at $q$ it has subsequences tending to $1/4$ and $3/4$. The surface has nonconstant bounded harmonic functions. In fact the limit is $1/2$ at the entire central circle and fails at every other point.

## 1. A symmetric hyperbolic cylinder

Take
$$
M=\mathbb{R}\times(\mathbb{R}/2\pi\mathbb{Z}),\qquad g=dr^2+\cosh^2 r\,d\vartheta^2.
$$
The metric dominates the complete product metric and gives the same local topology. A Cauchy sequence for $g$ converges first in the product and then in $g$ by local comparability. Thus it is metrically and geodesically complete, and $d\mu=\cosh r\,dr\,d\vartheta$ has infinite mass. The map $(r,\vartheta)\mapsto(-r,\vartheta)$ is an isometry.

The Laplacian is $\Delta=\partial_r^2+\tanh r\,\partial_r+\operatorname{sech}^2 r\,\partial_\vartheta^2$. The diffusion $X_t=(R_t,\Theta_t\bmod 2\pi)$ with generator $\Delta$ is given via the lifted SDE
$$
dR_t=\sqrt{2}\,dB_t+\tanh(R_t)\,dt,\qquad
d\Theta_t=\sqrt{2}\operatorname{sech}(R_t)\,dW_t
$$
with independent unit-variance Brownian motions. Both coefficients are bounded and Lipschitz on the covering coordinate plane. There is no explosion and its transition law is the minimal Riemannian heat kernel for the $\Delta$ convention in the question.

Let
$$
h(r)=\frac12+\frac{1}{\pi}\arctan(\sinh r).
$$
It is strictly increasing from 0 to 1 and satisfies $h'=\operatorname{sech} r/\pi$, so $\Delta h=0$. This proves failure of the $L^\infty$-Liouville property. The bounded martingale $h(R_t)$ has an almost-sure limit. Its expected total quadratic variation is finite by the Itô isometry and the uniform $L^2$ bound. On the event of an interior limit in $(0,1)$, $R_t$ would converge to a finite value, forcing infinite integral of $2h'(R_t)^2$, a contradiction. Thus $R_t\to\zeta\infty$ almost surely for an eventual end sign $\zeta=\pm1$, and $\mathbb P_x(\zeta=+1)=h(r_x)$ by bounded convergence. The radial SDE and the Brownian strong law give
$$
\frac{R_t}{t}\ \longrightarrow\ \zeta \quad\text{almost surely}.
\tag{1}
$$
Indeed $\tanh R_t\to\zeta$, so its Cesàro average tends to $\zeta$.

## 2. The original cutoff is asymptotically an Abel average

Write $s=2\epsilon$. For any fixed $x\in M$ and any $R>0$, Tonelli and the heat-kernel transition identity give
$$
\int_{E\setminus B_R(x)}\mathcal K_{2\epsilon}(y,x)\,d\mu(y)
=\frac{\epsilon}{\Gamma(1-\epsilon)}
\int_0^\infty t^{-1-\epsilon}\,
\mathbb P_x(X_t\in E\setminus B_R(x))\,dt .
\tag{2}
$$
We show that this differs by $o(1)$ as $\epsilon\downarrow0$ from
$$
\mathcal A_\epsilon(x)=\int_1^\infty \epsilon t^{-1-\epsilon}\mathbb P_x(X_t\in E)\,dt.
\tag{3}
$$
For short times the SDE supplies the local exponential bound. If $x=(r_0,\vartheta_0)$, the path first along the parallel at height $r_0$ then along the meridian gives
$d_g(x,X_t)\le |R_t-r_0|+\cosh(r_0)|\Theta_t-\Theta_0|$.
The drift of the radial coordinate is bounded by 1, and the angular martingale has quadratic variation at most $2t$. The Gaussian tail for the radial Brownian term and the exponential martingale tail for the angular term yield, for all sufficiently small $t$, $\mathbb P_x(X_t\notin B_R(x))\le C_{x,R}e^{-c_{x,R}/t}$. As a result the integral of $\epsilon t^{-1-\epsilon}\mathbb P_x(X_t\notin B_R(x))$ over $(0,1)$ tends to zero. For $t\ge1$, any point in $B_R(x)$ has $|R_t-r_0|\le R$, whose probability tends to zero by (1). A bounded function tending to zero has Abel average (3) tending to zero: the mass of $[1,T]$ is $1-T^{-\epsilon}\to0$ for fixed T, and the tail integrand is uniformly small for large T. This removes the ball at large times. Finally $1/\Gamma(1-\epsilon)\to1$, and the total mass of the probability density in (3) is 1. This proves the reduction for every fixed radius individually.

## 3. End choice on alternating radial annuli

For $k\ge0$, put $b_k=2^{2^k}$, $A_k=e^{b_k}$. On the two reflected shells $A_k\le |r|<A_{k+1}$, define $E$ to consist of all circles in the positive end when k is even, and all circles in the negative end when k is odd. For $|r|<A_0$ take $E=\{r>0\}$ in that strip. The convention on the central circle has no effect on the integrals. This is one Borel set with locally finite smooth circular boundary. It also meets a finite localized $s_\circ$-perimeter assumption for some bounded open $\Omega$, if used in defining heat densities. Choose a small ball $\Omega$ with closure in the region $0<r<A_0$. Its distance to the complement of E is positive. There are no contributions from $E^c\cap\Omega$, and the above short-time bound is uniform on $\overline\Omega$; the long-time integral at fixed $s_\circ\in(0,1)$ is integrable by mass at most 1. This proves finiteness via the kernel definition.

Reflection in $r=0$ exchanges $E$ and its complement up to a null set. For any $p=(0,\vartheta_0)$, the heat kernel from p is invariant under reflection and has mass one. Hence $\mathbb P_p(X_t\in E)=1/2$ for all $t>0$. Equations (2)–(3) imply density $1/2$ at p for every R.

For $q=(\operatorname{arsinh}1,\vartheta_0)$, $h(r_q)=3/4$. Set $\epsilon_k=(b_kb_{k+1})^{-1/2}$. For the probability measure with density $\epsilon_k t^{-1-\epsilon_k}$ on $t\ge1$, the mass of the time window $[2A_k,A_{k+1}/2]$ tends to 1. In fact that mass is
$$
e^{-\epsilon_k(b_k+\log 2)}-e^{-\epsilon_k(b_{k+1}-\log 2)}\to 1,
$$
as $b_{k+1}/b_k\to\infty$. By (1) the probability that $\operatorname{sgn}R_t=\zeta$ and $|R_t|/t\in(1/2,2)$ tends to 1, uniformly in $t\ge T$ as $T\to\infty$. This uniform numerical form follows directly from convergence as a real parameter $t\to\infty$, or by taking the probability of the almost-sure eventual event for all $t\ge T$. On that event, for t in the time window, $A_k<|R_t|<A_{k+1}$, so membership in $E$ agrees with the selected end event. The error in replacing (3) by the selected end probability is at most the outside time-window mass plus $\sup_{t\ge2A_k}\mathbb P_q(\text{event fails at }t)$, which tends to zero. The two subsequential values of (3) are consequently $h(r_q)=3/4$ and $1-h(r_q)=1/4$. The same reasoning works with any starting height $r_q\ne0$, where these two values differ. Via (2) this proves the nonexistence for every fixed R from the problem.

## Precedents and distinction

The [original paper, §3](https://arxiv.org/html/2306.11590v5#S3), cites [Dipierro–Figalli–Palatucci–Valdinoci, Example 2.8](https://arxiv.org/abs/1204.0754) for oscillation of the heat/fractional density in flat space, where the $L^\infty$-Liouville theorem makes the nonexistence the same at all points. The logarithmically separated scales play a related role here. The same two-point question remains posed in [Gennaioli's thesis §3.6.1](https://iris.sissa.it/retrieve/37828cdf-92cd-4da6-8fe8-9c437324563f/PhD_Thesis_Luca_Gennaioli.pdf#page=66). A same-author [2026 preprint](https://arxiv.org/abs/2603.29823) concerns different Duhamel inequalities. The author pages, preprints and indexed issue/PR/Lean search did not locate this explicit two-point witness. The new return in this proof is the exact symmetry cancellation at one point combined with the distinct escape probabilities seen by the same set from another. No claim is made that the termwise hyperbolic diffusion facts are new.
