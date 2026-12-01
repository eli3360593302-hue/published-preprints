# Exact local chi-squared decay for mean-field Langevin dynamics

[Research question card](../../../problems/open-systems/exact-local-chi-squared-decay-for-mean-field-langevin-dynamics-25605405-477.md)

## Original problem

Let tau>0, let F:P_2(R^d)->R be displacement-smooth, and let nu be a stationary measure for the mean-field Langevin dynamics partial_t mu_t = div(mu_t grad F'[mu_t]) + tau Delta mu_t, so that F'[nu]+tau log nu is constant on R^d. Assume nu satisfies the Poincare inequality int |grad f|^2 dnu >= c_PI int |f|^2 dnu for every f in L^2(nu) with int f dnu=0, and assume that for some tau_0 in 0,tau), int int F''[nuf(x)f(y)dnu(x)dnu(y) >= -tau_0 int |f|^2 dnu for every such f. Also assume the finite derivative bounds M_11=sup_{x,y}|grad_x grad_y F''nu|_op, M_111=sup_{mu,x,y,z}|grad_x grad_y grad_z F'''mu|_op, and M_12=sup_{mu,x,y}|grad_x grad_y^2 F''mu|_op. Writing f_t=dmu_t/dnu-1, define on L^2(nu) the integral operator (Kf)(x)=int F''nuf(y)dnu(y) and the unbounded weighted elliptic operator Lf=-(1/nu)div(nu grad f). Prove rigorously that the exact local exponential convergence rate in chi-squared divergence chi^2(mu_t||nu)=||f_t||_{L^2(nu)}^2, whose currently proved lower bound is 2(tau-tau_0)c_PI, is 2 sigma, where sigma=min{Re(lambda): lambda belongs to spectrum(tau L+LK)} (with a precise realization/domain of tau L+LK on the mean-zero perturbation space).

[Section 3.1.3](https://arxiv.org/abs/2602.11999)

## Result

Exact local chi-squared decay for mean-field Langevin dynamics.

Under all those hypotheses on $\mathbb R^d$, the optimal uniform local exponential rate of $\chi^2(\mu_t\|\nu)$ is $2\sigma$, where $\sigma$ is the bottom of the spectrum of $\tau L+LK$ on mean-zero $L^2(\nu)$ with the domain specified below. The endpoint rate is attained on a whole $\chi^2$ neighborhood, with a constant independent of time and of the initial condition in that neighborhood. The argument applies to a bottom of essential spectrum as well as a lowest eigenvalue.

## Proof and verification

Guillaume Wang and Lénaïc Chizat, [Local convergence of mean-field Langevin dynamics: from gradient flows to linearly monotone games](https://arxiv.org/html/2602.11999#S3.SS1.SSS3), §3.1.3, together with Assumption A and Theorem 3.1. Use the source's displacement-smoothness, stationary law, Poincaré inequality, second-variation lower bound with $\tau_0<\tau$, and the finite bounds $M_{11},M_{111},M_{12}$. Work with the density ratio perturbations of the original probability solutions with finite second moment.

**Scope.** Under all those hypotheses on $\mathbb R^d$, the optimal uniform local exponential rate of $\chi^2(\mu_t\|\nu)$ is $2\sigma$, where $\sigma$ is the bottom of the spectrum of $\tau L+LK$ on mean-zero $L^2(\nu)$ with the domain specified below. The endpoint rate is attained on a whole $\chi^2$ neighborhood, with a constant independent of time and of the initial condition in that neighborhood. The argument applies to a bottom of essential spectrum as well as a lowest eigenvalue.

## Operator and domain

Let $H=L^2_0(\nu)$ and $V=H^1(\nu)\cap H$, with the form domain understood as the closure of smooth functions in the weighted first Sobolev norm. This agrees with the distributional weighted Sobolev space here, by compact cutoffs and local smoothing since the stationary density is positive and locally regular. Let $L$ be the positive self-adjoint operator on $H$ of the closed form $\int|\nabla h|^2\,d\nu$. The notation $\nabla^*$ is the weak adjoint, so $L=\nabla^*\nabla$ and $L\ge c_{\rm PI}>0$.

Put $k=F''[\nu]$, taking its symmetric representative. Center the kernel in both variables with respect to $\nu$ to define $K_0:H\to H$. This is precisely the operator $K$ in the question modulo constants, which do not affect $LK$. Indeed, first subtract $k(x,0)+k(0,y)-k(0,0)$. The remaining kernel is bounded by $M_{11}|x||y|$, by integrating its mixed derivative on two line segments. It is Hilbert–Schmidt by the finite second moment of $\nu$. Projection onto mean-zero in the output makes its restriction a bounded self-adjoint $K_0$. Its gradients are the original gradients, and
\[
 \|\nabla K_0 h\|_\infty\le M_{11}\Big(\int |y|^2\,d\nu(y)\Big)^{1/2}\|h\|_H
\]
by subtracting $\nabla_x k(x,0)$ against the mean-zero input. Hence $K_0:H\to V$ is bounded. These operations do not change the second-variation quadratic form on $H$.

Write $B=\tau I+K_0$ and $m=\tau-\tau_0>0$. Assumption A gives $B\ge mI$. Define $A=LB$ with
\[
 D(A)=\{h\in H:\ Bh\in D(L)\}.
\]
Equivalently $A=B^{-1/2}S B^{1/2}$, where $S$ is the positive self-adjoint operator of the form $s(g,g)=\|\nabla B^{1/2}g\|_\nu^2$ on $B^{-1/2}V$. To see this, the latter form is dense and closed by bounded invertibility of $B^{1/2}$. Testing against all $g'=B^{-1/2}v$, $v\in V$, shows that its operator domain is exactly $B^{-1/2}D(L)$ and $Sg=B^{1/2}LB^{1/2}g$ there. Thus this realization has real spectrum, and $\sigma=\inf\operatorname{spec}S\ge c_{\rm PI}m>0$. It need not be an eigenvalue. In particular
\[
 \|\nabla Bh\|_\nu^2\ge \sigma\langle Bh,h\rangle_\nu
 \quad(h\in V).
 \tag{1}
\]
Here $B$ maps $V$ to $V$, and $Bh\in V$ also implies $h\in V$ by $h=(Bh-K_0h)/\tau$. For the equivalent gradient-space formula in the source, $S^{-1}=B^{-1/2}L^{-1}B^{-1/2}$ gives
\[
 \sigma=\inf_{h\ne0}\frac{\langle Bh,h\rangle_\nu}{\langle L^{-1}h,h\rangle_\nu}.
\]
Taking $\Phi=\nabla L^{-1}h$ gives $\nabla^*\Phi=h$ and $\|\Phi\|_\nu^2=\langle L^{-1}h,h\rangle_\nu$. These fields are exactly the form domain of the divergence term on the closed gradient space, because the difference of any two gradient fields with the same divergence is gradient-orthogonal. The original mixed-kernel form agrees on them by the ordinary adjoint identity and the bounded mixed derivative. Thus the spectral formula also realizes the source's gradient-space Rayleigh quotient.

## Exact equation and energy identity

Set $f_t=d\mu_t/d\nu-1$. The actual equation (source (3.6)) is
\[
 \dot f=-LBf-\nabla^*\mathcal R(f),\qquad
 \mathcal R(f)=f\nabla K_0f+(1+f)\nabla R'[(1+f)\nu].
 \tag{2}
\]
Here $R$ subtracts the first and second variations at $\nu$ as in the source. Its Lemmas 3.9 and 3.10 and the quadratic transportation-variance inequality used there give
\[
 \|\nabla K_0 f\|_\infty\le M_{11}\|f\|_{H^{-1}_\nu},\quad
 \|\nabla R'[(1+f)\nu]\|_\infty
  \le (M_{12}+M_{111})c_{\rm PI}^{-1}\|f\|_H^2,\quad
 \|f\|_{H^{-1}_\nu}\le c_{\rm PI}^{-1/2}\|f\|_H.
\]
In particular, when $\|f\|_H\le 1$, $\|\mathcal R(f)\|_{L^2(\nu;\mathbb R^d)}\le C_R\|f\|_H^2$. The existing Theorem 3.1 yields an $L^\infty_t H$ bound by $C_0\|f_0\|_H$ on a sufficiently small sublevel, with $C_0$ fixed (one may take any fixed allowed $\varepsilon$ in that theorem). This justifies the uniform smallness and uses no desired sharp rate.

To verify admissibility of the energy test without assuming $f\in D(A)$, set $G=\nabla K_0 f+\mathcal R(f)$, which is in $L^2([0,T];L^2(\nu;\mathbb R^d))$ for every finite $T$. The scalar equation is $\dot f=-\tau Lf-\nabla^*G$. For clarity, its local energy regularity follows directly from the ordinary heat equation. With $u=\nu f$ written using the locally positive stationary density, its local distributional equation is $\partial_t u-\tau\Delta u=\nabla\cdot J$, where $J=\nu G-\tau f\nabla\nu$. Both $u$ and $J$ are locally $L^2$ in space-time. The density and its first derivative are locally bounded and the density is locally bounded from zero, by the stationary relation and first-variation regularity of the equation. For a smooth compact cutoff $\eta$,
\[
 (\partial_t-\tau\Delta)(\eta u)
 =\nabla\cdot(\eta J-2\tau u\nabla\eta)
   +\tau u\Delta\eta-\nabla\eta\cdot J .
\]
The forcing is an $L^2_tH^{-1}_x$ distribution and the initial trace is $\eta\nu f_0\in L^2_x$. The usual heat energy estimate gives $\eta u\in L^2_tH^1_x\cap C_tL^2_x$. This applies to the displayed distributional solution: uniqueness for the difference in $L^2_tL^2_x$ with zero distributional initial trace follows by dual testing against the backward heat equation (or Fourier transform). This proves $f\in L^2_tH^1_{\rm loc}$ up to initial time.

Now test the weighted equation against $\eta_R^2 f$, with cutoffs equal to one on balls of increasing radius, $\|\nabla\eta_R\|_\infty\le C/R$. With time regularization this is valid using the just established local regularity. Expand $\nabla(\eta_R^2 f)=\eta_R^2\nabla f+2\eta_R f\nabla\eta_R$. Young's inequality gives
\[
 \frac{d}{dt}\|\eta_R f\|_\nu^2+
   \tau_1\|\eta_R\nabla f\|_\nu^2
 \le C_\tau\bigl(\|\eta_R G\|_\nu^2+\|f\nabla\eta_R\|_\nu^2\bigr)
\]
for some fixed $\tau_1>0$. Integrating and using Fatou gives the global $L^2_tV$ bound. Equation (2) then gives $\dot f\in L^2_tV'$ and $f\in C_t H$. Since $B$ is bounded self-adjoint on $H$ and bounded $V\to V$, the Hilbert-space energy identity, obtained also by time regularization, permits testing the equation against $Bf$. Define $E(t)=\langle Bf_t,f_t\rangle_\nu$ and $Y(t)=\|\nabla B f_t\|_\nu$. Then
\[
 E'=-2Y^2-2\langle\nabla B f,\mathcal R(f)\rangle_\nu
       \le -2Y^2+2C E Y,
 \quad C=C_R/m.
 \tag{3}
\]
The $C_tH$ representative agrees with the original narrowly continuous probability path, so the conclusions apply at all times.

## Endpoint and optimality

By (1), $Y\ge\sqrt{\sigma E}$. Choose the original small sublevel smaller so that $C\sqrt{E(t)}\le\sqrt\sigma/2$ for all $t$, using the fixed rough bound of Theorem 3.1. On $Y\ge\sqrt{\sigma E}$ the right side of (3) is decreasing in $Y$. Thus for a.e. $t$,
\[
 E'\le-2\sigma E+2C\sqrt\sigma E^{3/2}.
\]
Where $\sqrt E>0$, differentiate to obtain $(\sqrt E)'\le-\sigma\sqrt E+C\sqrt\sigma E$. At zero the solution remains the equilibrium by uniqueness of the original dynamics. Scalar integration, or the standard logistic comparison, gives
\[
 \sqrt{E(t)}\le
 \frac{\sqrt{E(0)}e^{-\sigma t}}
      {1-\frac C{\sqrt\sigma}\sqrt{E(0)}(1-e^{-\sigma t})}
 \le 2\sqrt{E(0)}e^{-\sigma t}.
 \tag{4}
\]
The equivalent norms $m\|f\|_H^2\le E\le\|B\|\|f\|_H^2$ prove an endpoint $\chi^2$ estimate with prefactor $4\|B\|/m$. If $C=0$, the same result follows directly from (1).

To see sharpness on admissible probability laws, fix any real bounded $h\in H$. Then $1+\epsilon h$ is nonnegative for all sufficiently small $\epsilon>0$, its integral is one, and it preserves the finite second moment. Let $f^\epsilon$ be the solution with this initial perturbation, and $z=f^\epsilon/\epsilon-e^{-tA}h$. The linear solution is in the same energy class on finite intervals by the closed form of $S$. We have $z(0)=0$ and $\dot z=-LBz-\nabla^*\mathcal R(f^\epsilon)/\epsilon$. The energy identity and the elementary square bound yield
\[
 \frac{d}{dt}\langle Bz,z\rangle_\nu
 \le \|\mathcal R(f^\epsilon)/\epsilon\|_\nu^2
 \le C'\epsilon^2\|h\|_H^4 e^{-4\sigma t},
\]
where the second estimate uses (4). Thus $f^\epsilon(t)/\epsilon\to e^{-tA}h$ in $H$, for every fixed $t$, and even uniformly in $t$ by the last integrable upper bound. If any rate $r>2\sigma$ with uniform local radius and prefactor were possible for the original flow, the limit gives $\|e^{-tA}h\|_H^2\le C_r e^{-rt}\|h\|_H^2$ for every bounded mean-zero $h$. Bounded mean-zero directions are dense in $H$, by truncating and subtracting their means. Then bounded similarity with $S$ gives $\|e^{-tS}\|\le C''e^{-rt/2}$, whereas the spectral theorem gives exactly $\|e^{-tS}\|=e^{-\sigma t}$. This is impossible for $t\to\infty$. This tests the sharp uniform neighborhood rate, allowing individual initial conditions without a slow component to relax faster.

## Closest related work

Kalise, Moschen and Pavliotis, [Feedback Control and Local Convexification of Wasserstein Gradient Flows, arXiv:2603.13588v2](https://arxiv.org/html/2603.13588v2), Theorems A/B and §4, realize a self-adjoint compact-resolvent Hessian and prove nearby nonlinear stability for a controlled flow on the flat torus with additional Hölder and local well-posedness conditions. Their linear construction and the source's gradient-Hessian prediction locate the spectral quantity. The present argument works on the original $\mathbb R^d$ probability space at the full $\chi^2$ scale, gives the exact endpoint and sharpness, and neither assumes compact resolvent nor alters the flow by feedback. Searches by author names, preprint identifier, spectral-conjecture text, related authors' publication pages and GitHub did not locate a solution under the complete original hypotheses.
