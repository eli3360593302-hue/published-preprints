# Active Brownian motion with independent position and angle reset clocks

[Research question card](../../../problems/open-systems/active-brownian-motion-with-independent-position-and-angle-reset-clocks-6cfe5c64-ce6.md)

## Original problem

Determine the position and angular law when position and orientation of the original planar active Brownian particle are reset to the initial values by independent Poisson clocks.

Original overdamped planar constant-speed ABP with rotational diffusion on the circle, no added positional Brownian term. Independent position-to-origin rate r and angle-to-zero rate gamma, retaining the other state component in each event.

[Concluding discussion, p.15 first paragraph, original ABP Eq. (1)](https://arxiv.org/pdf/2008.03294#page=15)

## Result

Active Brownian motion with independent position and angle reset clocks.

The original planar active Brownian particle with propulsion speed $v>0$, rotational diffusivity $D>0$, and no translational Brownian term. The angular Brownian motion is reset to zero with rate $\gamma\ge0$, and the position is reset to the origin with an independent rate $r>0$. Each reset preserves the other component. Orientations are on the circle for the physical joint state. When $\gamma>0$, the same formulas with the real angle semigroup also give the full unwrapped angle law. Initial position $X_0=x_0$ and angle $\theta_0$ can be arbitrary; the source uses zero initialization.

## Proof and verification

Independent position and angle resets give a unique stationary joint law, an explicit finite-time transform, and a direction-dependent exponential tail. At equal clock rates the mean position agrees with simultaneous resetting, while the transverse variance is strictly smaller. The tail is strictly longer along the reset heading than against it whenever the angle reset rate is positive. [Kumar, Sadekar and Basu, arXiv:2008.03294, p. 15](https://arxiv.org/pdf/2008.03294#page=15)

**Scope.** The original planar active Brownian particle with propulsion speed \(v>0\), rotational diffusivity \(D>0\), and no translational Brownian term. The angular Brownian motion is reset to zero with rate \(\gamma\ge0\), and the position is reset to the origin with an independent rate \(r>0\). Each reset preserves the other component. Orientations are on the circle for the physical joint state. When \(\gamma>0\), the same formulas with the real angle semigroup also give the full unwrapped angle law. Initial position \(X_0=x_0\) and angle \(\theta_0\) can be arbitrary; the source uses zero initialization.

## 1. The exact joint law

Write \(e(\theta)=(\cos\theta,\sin\theta)\). Between position resets, \(X\) is the accumulated displacement from \(v e(\Theta_s)\). The angular generator and its unique stationary law are
$$
\mathcal A_\gamma f=D f''+\gamma(f(0)-f),\qquad
\pi_\gamma(e^{in\theta})=
\begin{cases}
1,&n=0,\\
\gamma/(\gamma+Dn^2),&n\ne0 .
\end{cases}
\tag{1}
$$
For \(\gamma=0\) this is the uniform law on the circle. For \(\gamma>0\), integrating the unreset real angular Brownian law over an independent exponential age gives the centered Laplace law of scale \(\sqrt{D/\gamma}\) on the line, whose projection is \(\pi_\gamma\). Similarly the angular law at time \(b\) from \(\theta_0\) is \(\pi_b=\delta_{\theta_0}e^{b\mathcal A_\gamma}\).

For a bounded angular test \(f\), set
$$
T_t(k)f(\theta)=\mathbb E_\theta\left[
    \exp\!\left(i v k\cdot\int_0^t e(\Theta_s)\,ds\right) f(\Theta_t)\right],
\quad
T_t(k)=e^{t(\mathcal A_\gamma+i v k\cdot e)} .
$$
Conditioning on the true last position reset gives
$$
\begin{split}
\mathbb E_{x_0,\theta_0}[e^{ik\cdot X_t}f(\Theta_t)]
={}&e^{-rt+ik\cdot x_0}\,\delta_{\theta_0}T_t(k)f\\
 &+\int_0^t r e^{-ra}\,\pi_{t-a} T_a(k)f\,da .
\end{split} \tag{2}
$$
The angle at that reset follows \(\pi_{t-a}\) because the position clock is independent and does not change the angle. The subsequent angular process still experiences its own resets. In stationarity the exact transform is
$$
\mathcal F_\infty(k;f)
 =r\pi_\gamma(r-\mathcal A_\gamma-i v k\cdot e)^{-1}f .
\tag{3}
$$
Equivalently, draw \(A\sim\operatorname{Exp}(r)\) independently of the angular process started from its stationary law, then use the pair \(\big(v\int_0^A e(\Theta_s)ds,\Theta_A\big)\). This law is invariant by constructing the independent clocks and stationary angular path on both sides of observation time zero. It is the unique invariant law. Indeed for \(\gamma>0\), the actual joint trajectory from any initial point couples to the stationary construction once the first shared angle reset has been followed by the first shared position reset. The sum of the two independent exponential waiting times bounds the coupling time. For \(\gamma=0\), angular convergence on the circle in total variation is exponential from the heat kernel. Conditioning as in (2) and using contraction of path kernels gives joint total-variation convergence since the age distribution is tight. For a random initial state, the same conclusion follows by averaging the convergence from each deterministic point. When unwrapped \(\gamma>0\), the same coupling applies with real angles.

One can evaluate (3) by a one-dimensional tridiagonal problem and a scalar correction. Let \(R_z(k)=(z-D\partial_\theta^2-i v k\cdot e)^{-1}\), and use \(z=s+\gamma\) for \(s>0\). The rank-one reset part gives
$$
(s-\mathcal A_\gamma-i v k\cdot e)^{-1}f
 =R_{s+\gamma}(k)f
 +\frac{\gamma\, (R_{s+\gamma}(k)f)(0)}
        {1-\gamma (R_{s+\gamma}(k)1)(0)}
      R_{s+\gamma}(k)1 .
\tag{4}
$$
The denominator is bounded away from zero since \(\|R_{s+\gamma}(k)\|\le1/(s+\gamma)\). In the Fourier basis the potential only couples neighboring modes, since \(k\cdot e(\theta)=((k_x-i k_y)e^{i\theta}+(k_x+i k_y)e^{-i\theta})/2\). Formula (2) together with (4), or its real-angle semigroup version with bounded tests, determines the actual joint law. Taking \(f(\theta)=e^{in\theta}\) for integer \(n\) gives all circular angular information. Real frequencies \(f(\theta)=e^{i\xi\theta}\) on the real angle give the unwrapped transform.

## 2. A same-rate distinction from synchronized resetting

Put \(\beta=D+\gamma\), \(u=\gamma/(D+\gamma)\), and \(w=\gamma/(4D+\gamma)\). The stationary mean of the propulsion velocity is \(m=v(u,0)\), and its instantaneous covariance is
$$
V=v^2\,\operatorname{diag}\left((1+w)/2-u^2,\ (1-w)/2\right).
$$
Since conditional means of the centered first angular harmonic decay at rate \(\beta\) by (1), the stationary velocity covariance at lag \(b\ge0\) is \(e^{-\beta b}V\). This refers to the propulsion between resets. Position jumps are excluded from the velocity observable. Conditioning on the independent last position age gives
$$
\mathbb E X_\infty=\frac m r,\qquad
\operatorname{Cov}(X_\infty)=\frac{mm^\mathsf T}{r^2}
  +\frac{2V}{r(r+\beta)}.
\tag{5}
$$
For the centered velocity integral, average \(2\int_0^A(A-b)e^{-\beta b}db\) over \(A\); this yields \(2/[r(r+\beta)]\). The mean-velocity contribution is the random age variance \(1/r^2\).

Set now \(\gamma=r\) and compare with the original simultaneous reset of position and angle at rate \(r\). In both models the mean along the reset heading is \(v/(r+D)\). Under synchronized resets, however, the free angular path since the last event starts at zero. For \(0\le a\le b\) its transverse correlation is \(\mathbb E(\sin\Theta_a\sin\Theta_b)=\tfrac12(1-e^{-4Da})e^{-D(b-a)}\). Averaging its integral over the last age gives
$$
\operatorname{Var}_{\rm sync} Y_\infty
 =\frac{4D v^2}{r(r+D)(r+4D)},\qquad
\operatorname{Var}_{\rm independent}Y_\infty
 =\frac{4D v^2}{r(2r+D)(r+4D)} .
\tag{6}
$$
The two clocks therefore change a stationary observable even at matched marginal reset rates and mean displacement.

## 3. Exact directional tail exponents

For a unit direction \(u_0\), put \(g(\theta)=v u_0\cdot e(\theta)\) and \(Y_t=\int_0^t g(\Theta_s)\,ds\) for an unposition-reset interval. Let \(\lambda(q)\) be the principal eigenvalue of \(\mathcal A_\gamma+qg\) on the circle for real \(q\). For \(t>0\), the corresponding Feynman–Kac operator is compact and strongly positive. Compactness follows from the circle heat semigroup and a bounded perturbation, truncating the Duhamel integral away from zero time before taking a norm limit. Positivity follows already from the no-reset heat paths and the bounded potential. Compact Perron theory gives a simple eigenvalue and an everywhere positive eigenfunction \(h_q\), which can be chosen in the generator domain by commutation with the whole semigroup. The eigenvalue is real-analytic in \(q\) by perturbation of this simple eigenvalue. Comparing the constant function with positive multiples of \(h_q\) gives
$$
c_q e^{t\lambda(q)}\le\mathbb E_\theta e^{qY_t}\le C_q e^{t\lambda(q)}
$$
uniformly in the initial angle. In particular \(\lambda\) is convex in \(q\), \(\lambda(0)=0\), and \(\lambda(q)\to\infty\) for \(q\to+\infty\). For the last fact, the unreset angular motion has an exponentially decaying but positive probability of staying in an arc with \(g\ge v/2\), obtained for every time from an interior start by the Dirichlet heat kernel on a smaller arc. The absence of angle resets multiplies this cost by \(e^{-\gamma t}\). Convexity gives a unique positive solution \(q_*\) of \(\lambda(q_*)=r\) with \(\lambda'(q_*)\ge r/q_*>0\).

With this \(q_*\) and its positive eigenfunction \(h=h_{q_*}\), the bounded-time likelihood process
$$
M_t=\exp(q_*Y_t-rt)\,h(\Theta_t)/h(\Theta_0)
$$
is a positive martingale. Its transformed angle has transition semigroup \(\widetilde P_t f=e^{-rt}h^{-1}e^{t(\mathcal A_\gamma+q_*g)}(hf)\). This is Markov and has a uniform minorization at time one from the no-reset circular heat kernel and the bounds on \(h\) and \(g\). Thus it mixes geometrically in total variation. If \(\ell\) is the left positive eigenfunctional normalized by \(\ell(h)=1\), its stationary law is \(\widetilde\pi(f)=\ell(hf)\). Differentiating the eigenvalue by Duhamel's formula on the left and right eigenvectors gives \(\widetilde\pi(g)=\lambda'(q_*)>0\). The ergodic average of \(g\) converges almost surely from every angle: the geometric total-variation estimate gives \(O(t)\) variance for the time integral of a bounded observable, so one can use Borel–Cantelli at integer square times and interpolate using the bounded integrand. Under the transformed law, \(Y_t\) thus eventually crosses every positive level.

Let \(\tau_x\) be the first time \(Y_t=x\), for \(x>0\). It has no overshoot because \(Y\) is continuous. Changing measure first on \(\{\tau_x\le T\}\) and then taking \(T\to\infty\) gives
$$
\mathbb E_\theta[e^{-r\tau_x};\,\tau_x<\infty]
 =e^{-q_*x}\,\widetilde{\mathbb E}_{\theta}\!\left[h(\Theta_0)/h(\Theta_{\tau_x})\right].
\tag{7}
$$
This expression lies between two positive constant multiples of \(e^{-q_*x}\), uniformly in the initial angle. For \(A\sim\operatorname{Exp}(r)\) independent, \(\Pr(Y_A>x)\le\Pr(\tau_x<A)\). For a lower bound, require \(\tau_{x+\delta}<A\) and \(A-\tau_{x+\delta}<\delta/v\). Since \(|\dot Y|\le v\), this guarantees \(Y_A>x\) up to null endpoint choices, and by the exponential age law it costs exactly a fixed factor \(1-e^{-r\delta/v}\) after reaching \(x+\delta\). Apply (7) and average the initial angle under \(\pi_\gamma\) as in (3). This proves the directional stationary tail with bounded multiplicative errors:
$$
0<c(u_0)e^{-q_*(u_0)x}
 \le\Pr(u_0\cdot X_\infty>x)
 \le C(u_0)e^{-q_*(u_0)x},\qquad x>0 .
\tag{8}
$$

For \(\gamma>0\), let \(q_+\) and \(q_-\) be the roots for directions \(+e(0)\) and \(-e(0)\). They satisfy the strict comparison \(q_+<q_-\). For the free angular Brownian motion at a given \(q>0\), let \(F_\pm(t)\) be the tilted expectation starting at heading zero for the two opposite directions. Rotation identifies \(F_-(t)\) with positive-heading tilt started at \(\pi\). Under the map \(\theta\mapsto\arccos(\cos\theta)\), these become reflected Brownian motions on \([0,\pi]\) started respectively at \(0\) and \(\pi\). Couple them by the same Brownian increments. The paths stay ordered by continuity and coalescence after the first meeting under pathwise uniqueness of reflected motion. Their integrated cosines are strictly ordered for every positive time because the paths are initially distinct. This proves \(F_+(t)>F_-(t)\) for \(t>0\).

The free angular tilted principal eigenvalue \(\lambda_0(q)\) agrees for the two directions by rotation. The Laplace integrals of \(F_\pm(t)\) diverge as the argument decreases to \(\lambda_0(q)\) by comparison with the free positive eigenfunction. A rank-one resolvent calculation for adding the angle reset, equivalent to (4) with real tilt, gives the reset principal eigenvalue \(\lambda_\pm(q)\) by
$$
\gamma\int_0^\infty e^{-(\lambda_\pm(q)+\gamma)t}F_\pm(t)\,dt=1
$$
in the strictly interior convergence domain. To see the identification, apply the free tilted resolvent at the root to the constant function and check the reset eigenvector equation, using the scalar root to normalize its value at zero. The eigenvector is positive and hence is the principal one. The strict order of \(F_\pm\) implies \(\lambda_+(q)>\lambda_-(q)\) for every \(q>0\). Evaluating at \(q=q_-\) proves \(q_+<q_-\), as claimed.

## Prior scope and proof reuse

The original article treats synchronized and separate single-variable resetting. The later work by Baouche, Franosch, Meiners and Kurzthaler gives the displacement characteristic function of angular resetting with position unreset. Its terminal test \(f=1\) is an input to the position marginal of (3) after the independent age average. Here conditioning on the last position age transfers the construction used in #27375 Eq. (2) and preserves the current angular motion. The joint transform, same-rate comparison, and directional tail use the actual two-clock process. The stationary velocity covariance in (5) concerns propulsion autocorrelation, one precise persistence observable. [Original ABP paper](https://doi.org/10.1103/PhysRevE.102.052129), [Angular-only resetting](https://arxiv.org/abs/2405.06769)
