# The critical exponent for strong tracking in quadratic systems

[Research question card](../../../problems/open-systems/the-critical-exponent-for-strong-tracking-in-quadratic-systems-6e9e8f3f-094.md)

## Original problem

Under their quadratic assumptions/saturation, when is arbitrary strong Lp approximate full-state tracking possible, beyond the known relaxation norm?

Original finite-dimensional real additive control x' + A x + f(x)=Bu with arbitrary linear A and homogeneous quadratic f, all finite positive horizons, original W1,p or stronger smooth target passing through prescribed initial state. Controls are actual smooth finite inputs, with trajectories defined across horizon. Distinguish state bounds not required by Definition 1.1 from the extra uniform bound in the weak Theorem 1.5.

[Rissel–Tucsnak JDE 477 (2026) 114597, author revised version §2 opening question p.8, Prop.2.1 growth hypothesis (2.1), Theorem 1.5 and Assumption 3.3/Theorem 3.5. Earlier arXiv:2511.12634v1 question before Example 1.9 and Remark 1.10.](https://www.manuel-rissel.de/papers/trackingqode25.pdf#page=8)

## Result

The critical exponent for strong tracking in quadratic systems.

The real finite-dimensional system $\dot x+Ax+f(x)=Bu$, with $f(x)=\Gamma(x,x)$ and $\Gamma$ bilinear, on any $[0,T]$, with an arbitrary initial state and actual smooth controls. For positive full-state tracking assume the source's finite saturation chain from $E_0=\operatorname{ran}B$ to $X$. The characterization at and above $p=2$ holds without saturation. The matching asymptotic state amplitude below $p=2$ covers one-step saturation and smooth targets violating the unactuated differential constraint.

## Proof and verification

Rissel and Tucsnak ask in §2 whether their quadratic saturation assumptions give strong $L^p$ tracking of the entire state. Under those assumptions the answer is affirmative for $1\le p<2$. At $p\ge2$, only targets obeying the original differential constraint in unactuated directions can be approximated. A uniform state bound also imposes that constraint below $p=2$. [Revised author manuscript, §2 and Proposition 2.1](https://www.manuel-rissel.de/papers/trackingqode25.pdf#page=8). [Journal article](https://doi.org/10.1016/j.jde.2026.114597)

**Scope.** The real finite-dimensional system $\dot x+Ax+f(x)=Bu$, with $f(x)=\Gamma(x,x)$ and $\Gamma$ bilinear, on any $[0,T]$, with an arbitrary initial state and actual smooth controls. For positive full-state tracking assume the source's finite saturation chain from $E_0=\operatorname{ran}B$ to $X$. The characterization at and above $p=2$ holds without saturation. The matching asymptotic state amplitude below $p=2$ covers one-step saturation and smooth targets violating the unactuated differential constraint.

1. Under Assumption 3.3, for $1\le p<2$ and any continuous target $\psi$ with $\psi(0)=x_0$, smooth physical controls give $\|x-\psi\|_{L^p}+|x(T)-\psi(T)|$ arbitrarily small, with solutions defined on the whole horizon. This includes all targets in the original $W^{1,p}$ definition. Arbitrary $L^p$ targets with a separately specified $x_0$ are also approximable in the trajectory norm by density.
2. For $2\le p<\infty$, the strong $L^p$ closure for a fixed $x_0$ consists exactly of the functions $\psi$ satisfying
   $$
   P\psi(t)=Px_0-\int_0^t P\big(A\psi(s)+f(\psi(s))\big)\,ds
   \quad\text{for almost every }t,
   \tag{1}
   $$
   where $P$ denotes orthogonal projection onto $(\operatorname{ran}B)^\perp$. For continuous admissible targets the same condition gives uniform approximation and terminal approximation. Thus full-state tracking of all targets in this exponent range requires $B$ to be onto.
3. Let $1\le p<2$, $\psi\in C^1$, $\psi(0)=x_0$ and suppose (1) fails. Any successful trajectory with error at most $\varepsilon$ has $\|x\|_\infty\ge c_\psi\varepsilon^{-p/(2-p)}$ for all sufficiently small $\varepsilon$. If the source's saturation holds in one step, that order can be attained simultaneously with endpoint error $O(\varepsilon)$.

## 1. Strong subcritical tracking by physical pulse controls

Write $\mathcal F(E)$ for the source's enlargement of a given subspace $E$. Every vector $\gamma\in\mathcal F(E)$ has a representation
$$
\gamma=\xi_0-\sum_{j=1}^k f(\xi_j),\qquad \xi_j\in E .
\tag{2}
$$
Suppose an additive forcing with values in $\mathcal F(E)$ produces a trajectory $w$ on $[0,T]$. To approximate it, first approximate the forcing in $L^1$ by a piecewise constant one. On a fixed ball containing $w$, the uncontrolled drift $x\mapsto -Ax-f(x)$ is Lipschitz. The integral difference equation and Grönwall, stopped at the first exit from a slightly larger ball, show that a sufficiently accurate forcing approximation produces a full-horizon trajectory $\bar w$ uniformly close to $w$. Fix that piecewise constant forcing $\bar\gamma$ and choose a representation (2) for each of its finitely many values.

Subdivide each constancy interval into cells of maximum length $h$. Fix a smooth real bump $\chi$ supported in $(0,1)$ with $\int_0^1\chi^2=1$. In a cell $J$ of length $\ell$ with forcing (2), take disjoint pulse intervals of length $\delta\ell/k$ inside $J$, for $0<\delta<1$ and each $1\le j\le k$. If $k=0$, take no pulses. On the interval $(a_j,a_j+\delta\ell/k)$ put
$$
\zeta(t)=\sqrt{k/\delta}\ \xi_j\,
\chi\!\left(\frac{t-a_j}{\delta\ell/k}\right)
\tag{3}
$$
and put zero elsewhere. This is a smooth $E$-valued function vanishing at both time endpoints. Homogeneity gives $\int_J f(\zeta)\,dt=\ell\sum_j f(\xi_j)$, with the same factor $\ell$ for every term irrespective of the pulse width. Furthermore,
$$
\begin{split}
 \left\|\int_0^{\,\cdot}\left(\sum_j f(\xi_j)-f(\zeta(t))\right)dt\right\|_\infty&\le C h,\\
 \|\zeta\|_{L^1}&\le C\sqrt{\delta},\qquad
 \|\zeta\|_{L^p}\le C_p\,\delta^{1/p-1/2},\qquad
 \|\zeta\|_\infty\le C\delta^{-1/2}.
\end{split}
\tag{4}
$$
In the first line, the indices and vectors are those of the current cell. Completed cells contribute zero. A partial cell contributes at most $2\ell\sum_j|f(\xi_j)|$. The other bounds follow by integrating (3) over its support and summing its disjoint contributions. Constants depend on the chosen finitely many decompositions and $T$, with no dependence on $h,\delta$.

On the actual system with $E$-valued additive forcing, use the control $\xi_0(t)+\dot\zeta(t)$ and set $x=v+\zeta$. Approximate the step function $\xi_0$ by a smooth $E$-valued input $\xi_{0,\mathrm{sm}}$ with arbitrarily small $L^1$ error $\rho$. Then the equation for $v$ is
$$
\begin{split}
\dot v+Av+f(v)
={}&\bar\gamma+\sum_j f(\xi_j)-f(\zeta)\\
&-A\zeta-\Gamma(v,\zeta)-\Gamma(\zeta,v)
+\xi_{0,\mathrm{sm}}-\xi_0 .
\end{split}
\tag{5}
$$
It starts at the same initial state. On a ball containing $\bar w$ with one unit of extra radius, the time integral of the last four terms in (5) is bounded by $C_R\|\zeta\|_1+\rho$. The signed quadratic residual on the first line has the small primitive in (4), even though its $L^1$ norm need not vanish. Compare the integral equations for $v$ and $\bar w$ up to the first exit of $v$ from the larger ball. Grönwall gives
$$
\sup_{t}|v(t)-\bar w(t)|\le C_R'(h+\sqrt\delta+\rho).
\tag{6}
$$
Choosing $h,\delta,\rho$ sufficiently small prevents any exit. For every fixed construction the input is smooth and finite, and (6) gives existence up to $T$, irrespective of possible blow-up in the uncontrolled dynamics. Returning to $x=v+\zeta$ gives arbitrarily small strong $L^p$ error for $p<2$ by (4), as well as terminal approximation because $\zeta(T)=0$.

Apply this step successively along the source's finite chain $E_{j+1}=\mathcal F(E_j)$, starting with the fully actuated forcing $\gamma=\dot\psi+A\psi+f(\psi)$ for a smooth target. Smooth curves with the same endpoints approximate the continuous targets uniformly. Each finite reduction uses an actual globally defined trajectory and can preserve it in $L^p$ and at $T$ within an arbitrarily small tolerance, starting from the same $x_0$. Allocate the errors over the finite chain. In the last step the smooth forcing has values in $E_0$ and is realized by a fixed linear right inverse of $B$ on its range. This proves the positive assertion.

## 2. The exact strong closure at $p\ge2$

Every actual solution satisfies (1) for itself, since $PBu=0$. Strong $L^p$ convergence for $p\ge2$ on a finite interval implies strong $L^2$ convergence. The difference of the projected drifts converges in $L^1$ because
$$
\|f(x)-f(\psi)\|_{L^1}
\le C\big(\|x\|_{L^2}+\|\psi\|_{L^2}\big)\|x-\psi\|_{L^2}.
\tag{7}
$$
Thus the right side of (1) converges uniformly, which preserves the projected integral identity and its prescribed initial value. In particular, any continuous target with that initial value that violates (1) is excluded even for arbitrary integrable controls.

For sufficiency, let $a=(I-P)\psi$ and let $z$ be the continuous representative of $P\psi$ from (1). Approximate $a$ in $L^p$ by smooth $E_0$-valued paths $a_n$ with $a_n(0)=(I-P)x_0$, using local endpoint modifications if necessary. If $a$ is continuous, choose uniform approximants preserving both endpoints. Solve
$$
\dot z_n=-P\big(A(a_n+z_n)+f(a_n+z_n)\big),\qquad z_n(0)=Px_0 .
\tag{8}
$$
Up to the first time $z_n$ leaves a fixed ball around $z$, the integral of the Lipschitz coefficient in the $z$ variable is bounded by $C\int_0^T(1+|a_n|)\,dt$, uniformly finite. The forcing difference from $a_n-a$ has $L^1$ norm at most $C\|1+|a_n|+|a|\|_{L^2}\|a_n-a\|_{L^2}$, which tends to zero. Grönwall prevents exit and gives uniform $z_n\to z$. Consequently $x_n=a_n+z_n$ converges to $\psi$ in $L^p$, or uniformly for continuous $\psi$. Equation (8) ensures $\dot x_n+Ax_n+f(x_n)\in E_0$. The same right inverse of $B$ gives smooth physical controls. If $B$ is not onto, there are smooth targets violating (1): prescribe an initial derivative whose projected value differs from $-P(Ax_0+f(x_0))$. This proves the stated threshold.

## 3. The compulsory amplitude and its one-step sharpness

Let $\psi$ be a smooth incompatible target with the original initial value. Test the projected differential form of (1) using some smooth, compactly supported time test with nonzero scalar defect $\kappa>0$. For $e=x-\psi$, subtract that test against the equation for $x$. The linear terms in the defect and the two mixed terms $\Gamma(\psi,e)$, $\Gamma(e,\psi)$ are bounded by $C_\psi\|e\|_1$. The last term is bounded by $C\|e\|_2^2$. Hence if $\|e\|_p\le\varepsilon$ with $p<2$,
$$
\kappa\le C_\psi\varepsilon+C_\psi(\|x\|_\infty+\|\psi\|_\infty)^{2-p}\varepsilon^p .
\tag{9}
$$
This yields the lower bound on amplitude and in particular rules out full-state strong approximation with a uniform bound even below $p=2$. It also explains why the uniform-state-bound guarantee of the source's weak tracking theorem cannot transfer to the stronger topology.

For one-step saturation, fix representations (2) for each of the signed elements of a basis of $X$. Every bounded collection of forcing vectors then has representations (2) with a uniformly bounded number and size of terms. Use the positive and negative coordinate parts, multiplying the corresponding pulse vectors by the square roots of their nonnegative coefficients. For a $C^1$ target, its smooth or continuous realizing forcing is bounded. The piecewise constant approximants can be chosen bounded and with $L^1$ error $O(\varepsilon)$. All constants in (4)–(6) can therefore be taken uniformly for these approximants. Choose $h,\rho=O(\varepsilon)$ and $\delta$ of order $\varepsilon^{2p/(2-p)}$. Then $\sqrt{\delta}=O(\varepsilon)$ for $p\ge1$, the $L^p$ pulse norm is $O(\varepsilon)$, and (4) gives $\|x\|_\infty=O(\varepsilon^{-p/(2-p)})$. The endpoint error is $O(\varepsilon)$. Changing the fixed constants in the mesh and duty cycle gives any specified error tolerance. This proves sharpness for the stated class.

For example the source's three-state model has $\dot x_2=x_1^2-x_3^2$ and direct actuation on $x_1,x_3$. It is one-step saturated by (2), since the two coordinate pulses provide opposite second-component drift. Thus it has strong tracking for every $1\le p<2$. The plateau target in the arXiv example violates (1) and cannot be approximated in $L^2$ or a stronger $L^p$ norm. Its original Remark 1.10 extends that obstruction to all $p\ge1$, but subcritical concentration permits it. The revised author manuscript replaces the older claim by the growth-dependent Proposition 2.1, which is consistent with the threshold above. [Earlier arXiv v1, Example 1.9 and Remark 1.10](https://arxiv.org/pdf/2511.12634v1#page=7). [Revised author manuscript, §2](https://www.manuel-rissel.de/papers/trackingqode25.pdf#page=8).

The proof reuses the source's saturation rule (2) and shifted-state representation (5). Its new return is the concentrated implementation (3)–(4), which preserves the net quadratic drift and spends a vanishing subcritical state norm. Classical short, large controls for endpoint saturation alone do not specify this whole-trajectory topology or amplitude threshold. [Source Definitions 3.2–3.3 and §§4–6](https://www.manuel-rissel.de/papers/trackingqode25.pdf#page=13). [Related endpoint saturation, arXiv:2610.29914v2](https://arxiv.org/abs/2610.29914v2).
