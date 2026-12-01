# Inertial chiral resetting depends on whether velocity is carried across the reset

[Research question card](../../../problems/open-systems/inertial-chiral-resetting-depends-on-whether-velocity-is-carried-across-the-reset-cd665121-5e1.md)

## Original problem

Extend the original joint position-orientation Poisson resetting framework to an inertial chiral particle and determine whether retaining or resetting the newly present velocity changes the predicted displacement and velocity moments.

Two-dimensional underdamped propulsion with translational inertia, finite chirality, positive thermal and rotary diffusion, same simultaneous reset of position and heading. Literal original protocol carries velocity through the reset; compare physical quench to zero at the same event. Original source does not separately prescribe a velocity reset convention.

[Shee arXiv:2508.12223v2 §V last sentence inertial-systems extension, with original joint position/angle reset at rate r and finite chirality; antecedent inertial cABP model DOI 10.1088/1367-2630/ae5f40](https://arxiv.org/html/2508.12223v2#S5)

## Result

A planar inertial chiral active Brownian particle with fixed velocity relaxation time $\tau>0$, translational noise parameter $D>0$, angular diffusivity $d>0$, intrinsic angular velocity $\Omega$, and propulsion speed $v>0$. Poisson resetting at any rate $r>0$ puts position at the origin and heading at a fixed direction. Equations (2)–(9) give exact stationary law renewal, finite-parameter stationary MSD and exact finite angular-polynomial equations for all transient or stationary moments of total position/velocity degree at most four, for both velocity rules. At large $r$ the literal inherited-velocity protocol has MSD of order $r^{-2}$ and a limiting radial excess kurtosis between 2 and 5. Velocity quenching gives order $r^{-3}$ and kurtosis 19. Both stationary position laws tend to the overdamped model as $\tau\downarrow0$ at fixed physical coefficients and rate.

## Proof and verification

Original question: Shee, [Phys. Rev. E 113 (2026), 025424, §V](https://doi.org/10.1103/xvkg-qcjq), [arXiv:2508.12223v2 §V final sentence](https://arxiv.org/html/2508.12223v2#S5), which explicitly asks to extend the joint position–orientation reset framework to inertial systems. The source only names position and heading as the reset resources. An inertial system adds a velocity, so we analyze literal inheritance of velocity and compare it with the distinct implementation that also quenches velocity to zero.

**Scope.** A planar inertial chiral active Brownian particle with fixed velocity relaxation time \(\tau>0\), translational noise parameter \(D>0\), angular diffusivity \(d>0\), intrinsic angular velocity \(\Omega\), and propulsion speed \(v>0\). Poisson resetting at any rate \(r>0\) puts position at the origin and heading at a fixed direction. Equations (2)–(9) give exact stationary law renewal, finite-parameter stationary MSD and exact finite angular-polynomial equations for all transient or stationary moments of total position/velocity degree at most four, for both velocity rules. At large \(r\) the literal inherited-velocity protocol has MSD of order \(r^{-2}\) and a limiting radial excess kurtosis between 2 and 5. Velocity quenching gives order \(r^{-3}\) and kurtosis 19. Both stationary position laws tend to the overdamped model as \(\tau\downarrow0\) at fixed physical coefficients and rate.

## 1. Actual inherited velocity at the last reset

Write the two spatial axes as a complex coordinate and rotate the prescribed heading to \(1\). Between resets \(X,V\in\mathbb C\), \(U=e^{i\Theta}\), and

$$
dX=V\,dt,\qquad
dV=\frac{-V+v U}{\tau}\,dt+\frac{\sqrt{2D}}{\tau}\,dW,\qquad
d\Theta=\Omega\,dt+\sqrt{2d}\,dB ,
\tag{1}
$$

where \(W\) is standard planar Brownian motion, \(B\) is independent real Brownian motion, and the Poisson clock is independent. The resets are \( (X,V,U)\mapsto(0,V,1)\) for inheritance and \( (X,V,U)\mapsto(0,0,1)\) for quenching. Equation (1) is the free inertial chiral model with inertia only in translation.

Let \(K_\tau(a)=1-e^{-a/\tau}\) and \(U_s^0=e^{i(\Omega s+\sqrt{2d}B_s)}\) for a fresh segment after a reset. With age \(a\) and actual start velocity \(V_-\), the free solution for the position is

$$
X(a)=\tau K_\tau(a)V_-+
v\int_0^a K_\tau(a-s)U_s^0\,ds
+\sqrt{2D}\int_0^a K_\tau(a-s)\,dW_s.
\tag{2}
$$

Its companion velocity is

$$
V(a)=e^{-a/\tau}V_-+Y(a),\qquad
Y(a)=\frac v\tau\int_0^a e^{-(a-s)/\tau}U_s^0\,ds+
\frac{\sqrt{2D}}{\tau}\int_0^a e^{-(a-s)/\tau}\,dW_s .
\tag{3}
$$

In stationarity the age \(A\) is exponential of rate \(r\). The pre-reset velocity \(V_-\) for inheritance has its true stationary marginal distribution and is independent of the age and the fresh segment noises. To see this without substituting a newly sampled equilibrium velocity into the physical process, construct it on the entire time axis. The backward gaps earlier than the last reset are independent exponential intervals, independent of \(A\); all angular and Brownian marks of those intervals are independent of the fresh marks. The pre-reset velocity is determined by these earlier gaps and marks through the exponentially stable filter (1). Each gap has the same exponential law as the age at a stationary time, so the marginal law of \(V_-\) equals the stationary velocity law at that time. Equivalently, if \(V'\) is an independent copy of that velocity and independent of the pair \((A,Y(A))\), the marginal fixed-point equation is

$$
V_-\ \overset{\mathrm{law}}=\ e^{-A/\tau}V'+Y(A).
\tag{4}
$$

The joint dependence of \(Y(A)\) on the same \(A\) is retained in (4). Repeated use of (3) backward converges because of the exponential filter. The active forcing is bounded by \(v\) and the accumulated thermal filter has centered Gaussian covariance \((D/\tau)I_2\). In particular every finite velocity moment exists. For the literal protocol the law of \(X\) is (2) with this actual \(V_-\). For quenching it is (2) with \(V_-=0\).

These laws are unique. Couple two instances with the same future resets and driving noises. At the first reset their headings and positions coincide. Inheritance leaves a velocity difference that then decays as \(e^{-t/\tau}\), while every subsequent event clears the position difference again. Quenching couples the whole state at the first event. This proves attraction to the stationary construction and excludes another stationary law.

## 2. Finite-parameter MSD and all fourth moments

Use \(\chi=0\) for inheritance and \(\chi=1\) for quenching, and put \(q=r+d-i\Omega\). For any stationary realization let

$$
\mu_U=\mathbb E U,\qquad
\mu_V=\mathbb E V,\qquad
L=\mathbb E(V\bar U),\qquad E_V=\mathbb E|V|^2 .
$$

Taking stationary means of (1) including the actual jump updates gives

$$
\begin{split}
\mu_U&=r/q,\qquad
\mu_V=\frac{v\mu_U}{1+\chi r\tau},\qquad \mathbb E X=\frac{\mu_V}{r},\\
L&=\frac{v/\tau+(1-\chi)r\mu_V}{\tau^{-1}+\bar q},\\
E_V&=\frac{2v\operatorname{Re}L/\tau+4D/\tau^2}{2/\tau+\chi r}.
\end{split}
\tag{5}
$$

For example the reset term in \(\mathbb E(V\bar U)\) is \(r[(1-\chi)\mu_V-L]\), since \(\bar U\) becomes 1 and \(V\) is retained precisely when \(\chi=0\). The thermal quadratic-variation contribution to \(\mathbb E|V|^2\) is \(4D/\tau^2\) in two dimensions. Two further stationary balances give

$$
\mathbb E(X\bar U)=L/\bar q,\qquad
\mathbb E(X\bar V)=\frac{E_V+(v/\tau)L/\bar q}{\tau^{-1}+r},
\qquad
\mathbb E|X|^2=\frac2r\operatorname{Re}\mathbb E(X\bar V).
\tag{6}
$$

These formulas retain chirality at any finite parameter values. In particular, with genuinely inherited velocity \(\mathbb E X=v/q\): both the parallel and the transverse stationary mean are independent of the inertia. Simultaneously quenching velocity reduces each by \(1/(1+r\tau)\).

Here is an exact finite evaluation procedure for the full fourth-moment response. For nonnegative integers \(a,b,c,e\) and integer \(m\), let \(f_{abcem}=X^{a}\bar X^{b}V^{c}\bar V^{e}U^m\). Retain the finite set \(a+b+c+e+|m|\le4\). The between-reset generator on this monomial is the sum of the following terms, omitting any row multiplied by a zero exponent:

$$
\begin{array}{ll}
a f_{a-1,b,c+1,e,m}+b f_{a,b-1,c,e+1,m}
    &\text{position transport},\\
\bigl[-(c+e)/\tau-dm^2+im\Omega\bigr]\,f_{abcem}
    &\text{velocity relaxation and free angle},\\
(v/\tau)\bigl[c f_{a,b,c-1,e,m+1}+e f_{a,b,c,e-1,m-1}\bigr]
    &\text{propulsion},\\
(4D/\tau^2)c e\, f_{a,b,c-1,e-1,m}
    &\text{thermal acceleration}.
\end{array}
\tag{7}
$$

Add to (7) the term \(r(f\circ R_\chi-f)\), with the exactly specified reset map. For inheritance \(f\circ R_0=0\) if \(a+b>0\) and \(f\circ R_0=V^c\bar V^e\) otherwise. For quenching \(f\circ R_1=0\) whenever \(a+b+c+e>0\), and equals 1 otherwise. Every monomial in these rules stays in the indicated finite set.

The ordinary linear ODE for its expectations gives all transient fourth moments for every initial joint law with finite fourth moments. The stationary version gives a finite triangular evaluation independent of any infinite hierarchy. Start with \(\mathbb E1=1\) and base angular moments \(r/(r+dm^2-im\Omega)\). Then increase total polynomial degree \(a+b+c+e\), handling the smaller position exponent \(a+b\) first within that degree. In pure velocity rows compute \(m=0\) first so that the inherited reset term with \(m\ne0\) is already available. All remaining diagonal coefficients have strictly negative real part: when \(a+b>0\), the reset contributes \(-r\); when \(a+b=0\) and \(c+e>0\), velocity relaxation contributes \(-(c+e)/\tau\), including in the one inherited row where a reset cancels. Thus this uniquely evaluates \(\mathbb E|X|^4\), \(\mathbb E|V|^4\), all other fourth moments, and both radial kurtoses at arbitrary parameters. Equations (5) and (6) extract the second moment explicitly.

## 3. Two incompatible rapid-reset scaling laws

Fix \(\tau,v,D,d,\Omega\) and send \(r\to\infty\). Set \(\sigma^2=D/\tau\) and \(E=rA\), so \(E\) is exactly exponential of rate one. At a stationary time in the inherited model, the angle has a free age \(A\) since heading reset. For any finite \(p\) the bound
\(\|U-1\|_{L^p}\le C_p(|\Omega|/r+\sqrt{d/r})\)
follows from the free phase over that exponential age. The stationary velocity is the stable convolution of \(vU\) with the exponential relaxation kernel plus the Gaussian thermal convolution, so its \(L^p\) distance from \(v+G_\sigma\) tends to zero, where \(G_\sigma\) is centered planar Gaussian with covariance \(\sigma^2 I_2\). The same marginal holds for \(V_-\), independently of \(E\) by §1.

In (2), \(r\tau K_\tau(E/r)\to E\) in all finite moments. The active contribution multiplied by \(r\) has norm \(O(r^{-1})\), since \(K_\tau(a-s)\le(a-s)/\tau\). The thermal contribution multiplied by \(r\) has norm \(O(r^{-1/2})\) by conditional Gaussian moments with covariance bounded by \(2Da^3 I_2/(3\tau^2)\). Consequently

$$
r X_{\rm inherited}\ \Longrightarrow\ E(v+G_\sigma)
\qquad\text{with convergence of every finite radial moment}.
\tag{8}
$$

Here \(E\) and \(G_\sigma\) are independent. Uniform higher moments follow already from (2), the bounded active part of \(V_-\), the uniform Gaussian thermal moments, and the fixed moments of \(E\). In particular

$$
\begin{split}
r^2\mathbb E|X_{\rm inherited}|^2 &\longrightarrow 2(v^2+2\sigma^2),\\
K_{\rm inherited}^\infty(r)
&\longrightarrow
3\,\frac{v^4+8v^2\sigma^2+8\sigma^4}{(v^2+2\sigma^2)^2}-1 .
\end{split}
\tag{9}
$$

The latter is strictly between 2 and 5 when \(v,D>0\). It uses the uncentered radial convention of the source, \(K=\mathbb E|X|^4/(2(\mathbb E|X|^2)^2)-1\).

For quenching the first term of (2) is absent. At scale \(r^{3/2}\) the active term tends to zero. Brownian scaling in the thermal term gives, conditional on \(E\),

$$
r^{3/2}X_{\rm quenched}\ \Longrightarrow\
\frac{\sqrt{2D}}\tau\int_0^E (E-s)\,dW'_s .
\tag{10}
$$

Indeed \(r K_\tau((E-s)/r)\to(E-s)/\tau\), bounded above by that limit; conditional Gaussian moments and the exponential age justify every finite moment limit. The conditional covariance in (10) is \(2DE^3 I_2/(3\tau^2)\). Its second and fourth absolute moments are \(8D/\tau^2\) and \(2560D^2/\tau^4\), using respectively \(\mathbb E E^3=6\) and \(\mathbb E E^6=720\). Hence

$$
r^3\mathbb E|X_{\rm quenched}|^2\longrightarrow 8D/\tau^2,
\qquad
K_{\rm quenched}^\infty(r)\longrightarrow19 .
\tag{11}
$$

The distinct exponents come from the two actual short-age mechanisms in the same model. Retaining velocity leaves an age-times-velocity flight. Quenching removes that term and leaves the time integral of thermal acceleration to leading order.

## 4. Return to the known overdamped model

At fixed \(r,D,d,\Omega,v\), both (2) laws tend to the original overdamped joint-reset law as \(\tau\downarrow0\), with convergence of finite radial moments. In the inherited branch the first term has \(L^p\) norm at most \(\tau\|V_-\|_p=O(\sqrt\tau)\), by the bounded active component and thermal variance \(D/\tau\). Replacing \(K_\tau(a-s)\) by 1 changes the active integral by at most \(v\tau\), and the Brownian integral by \(O(\sqrt\tau)\) in every fixed \(L^p\), uniformly in the random age. The remaining expression is the free overdamped segment with the same age and fixed reset heading. This gives a return to the original model, while (8)–(11) show that its inertial extension genuinely depends on the extra reset operation.

## Precedence and reuse

- [Patel et al., *Inertia–chirality interplay in active Brownian motion*, NJP (2026)](https://doi.org/10.1088/1367-2630/ae5f40) study the free underdamped chiral model. [Patel and Shee, arXiv:2602.21134](https://arxiv.org/abs/2602.21134) study complete velocity quenching without chirality and already identify the passive rapid-reset limit 19 and the \(r^{-3}\) MSD order in their full-reset system. The corresponding limits in (10)–(11) here agree. [*Resetting of underdamped Brownian motion*, PRE (2026)](https://doi.org/10.1103/qyl8-6q9h) compare passive velocity quenching with drawing a new Maxwell velocity. At \(v=0\) a Maxwell draw gives the same stationary single-segment position mixture as literal inheritance. With active propulsion the inherited \(V_-\) is the stationary driven velocity (4), with heading-reset dependence, and the explicit laws (5)–(9) capture this difference.
- The author publication list and exact-model prior searches were checked 2026-12-01. No same-scope fixed-parameter moment return for the chiral process with actual velocity inheritance or its rapid-reset law (8) was found in those sources.
- Reuse: #27461 v4906 Eq. (1) fixes the last reset age before evaluating observables. The new identity (2) keeps one additional **actual pre-reset state**, and (4) gives its law. Only the quenching branch reuses the full-state reset simplification. The renewal age from the overdamped solution saves the integration over event histories after the inherited velocity has been accounted for.
