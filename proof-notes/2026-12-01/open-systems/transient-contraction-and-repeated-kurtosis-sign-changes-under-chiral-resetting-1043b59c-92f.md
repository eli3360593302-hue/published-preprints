# Transient contraction and repeated kurtosis sign changes under chiral resetting

[Research question card](../../../problems/open-systems/transient-contraction-and-repeated-kurtosis-sign-changes-under-chiral-resetting-1043b59c-92f.md)

## Original problem

Analyze the time-dependent MSD, fourth moment and radial excess kurtosis for the original planar chiral active Brownian particle when joint resetting starts from the reset state.

Full Poisson simultaneous position-and-heading resetting, original planar CABP with fixed intrinsic angular velocity, positive thermal and rotary noise, positive rate, starts at the deterministic reset state. Tasks include the exact finite-time transient evolution rather than changing the rate between equilibrium samples.

[Shee 2508.12223v2 §V final paragraph, J. Phys. Rev. E 113 025424, Appendices B–D, transient original radial uncentered moments and Eq. (45)](https://arxiv.org/html/2508.12223v2#S5)

## Result

Transient contraction and repeated kurtosis sign changes under chiral resetting.

Original planar chiral active Brownian particle, reset at Poisson rate $r>0$ jointly in position and heading, started from the same deterministic reset state. The thermal diffusivity $D>0$, rotary diffusivity $d>0$, swim speed $v>0$, and angular velocity $\Omega$ are fixed. There is an exact threshold and count for transient MSD contractions. At each fixed physical parameter choice only finitely many radial kurtosis sign changes can occur. The number is unbounded across strictly positive physical parameters, and in a quantitative weak-noise family there are order $1/r$ sign changes before relaxation. The initial and final approach are determined exactly, including the case of zero stationary excess kurtosis.

## Proof and verification

Original question: Amir Shee, [*Steering chiral active Brownian motion via stochastic position–orientation resetting*, Phys. Rev. E 113, 025424, §V](https://doi.org/10.1103/xvkg-qcjq), [author preprint v2 §V](https://arxiv.org/html/2508.12223v2#S5). The conclusion explicitly leaves the detailed transient evolution of the MSD, fourth moment and excess kurtosis to further investigation. Appendices B–D already provide moment transforms. Here the target is the behavior of those same radial observables as time changes under one fixed reset protocol.

**Scope.** Original planar chiral active Brownian particle, reset at Poisson rate \(r>0\) jointly in position and heading, started from the same deterministic reset state. The thermal diffusivity \(D>0\), rotary diffusivity \(d>0\), swim speed \(v>0\), and angular velocity \(\Omega\) are fixed. There is an exact threshold and count for transient MSD contractions. At each fixed physical parameter choice only finitely many radial kurtosis sign changes can occur. The number is unbounded across strictly positive physical parameters, and in a quantitative weak-noise family there are order \(1/r\) sign changes before relaxation. The initial and final approach are determined exactly, including the case of zero stationary excess kurtosis.

## 1. Exact moment return from the same reset age

Take the origin and angle zero as the reset state, using rotation invariance for radial moments. Without a reset write its displacement as
\(Z^0_t=vA_t+\sqrt{2D}\,W_t\), in complex notation,
\(A_t=\int_0^t e^{i\Theta_s}\,ds\), \(\Theta_s=\Omega s+\sqrt{2d}\,B_s\), where \(W\) is standard planar Brownian motion independent of \(B\). Let \(m_j(t)=\mathbb E|Z^0_t|^j\) for \(j=2,4\). Given the last reset age, the free displacement is exact; the age has density \(r e^{-ra}\) before \(t\) and the no-reset atom \(e^{-rt}\) at \(t\). Hence

$$
M_j(t)= e^{-rt}m_j(t)+r\int_0^t e^{-ra}m_j(a)\,da,\qquad
M_j'(t)=e^{-rt}m_j'(t),\qquad
M_j^\infty=r\int_0^\infty e^{-ra}m_j(a)\,da .
\tag{1}
$$

Define \(a_j(t)=\mathbb E|A_t|^j\), \(\lambda_m=-dm^2+im\Omega\) and \(q=d-i\Omega\). Gaussian integration conditional on \(A\) gives

$$
\begin{split}
m_2(t)&=4Dt+v^2a_2(t),&
a_2'(t)&=2\mathop{\rm Re}\frac{1-e^{-qt}}{q},\\
m_4(t)&=32D^2t^2+16Dv^2t\,a_2(t)+v^4a_4(t).
\end{split}
\tag{2}
$$

The derivative of the second angular moment follows by ordering the two integration times and using the independent angular increments. The exact fourth moment has the following derivative, with \(a_4(0)=0\):

$$
a_4'(t)=4\sum_{\epsilon}
\int_{\substack{a,b,c\ge0\\a+b+c\le t}}
e^{\lambda_{-\epsilon_1}a+
   \lambda_{-(\epsilon_1+\epsilon_2)}b+
   \lambda_{\epsilon_4}c}\,da\,db\,dc .
\tag{3}
$$

The sum is over the six distinct orderings of two \(+1\) and two \(-1\) signs. To obtain it, expand the fourfold integral of \(e^{i(\Theta_{s_1}+\Theta_{s_2}-\Theta_{s_3}-\Theta_{s_4})}\) and order the times. Each sign ordering occurs four times. For each of the three gaps the Fourier index is the sum of the signs after it. Translation of the earliest time has no effect because all the signs sum to zero. Integration over that earliest time has length \(t-a-b-c\), and differentiating removes this factor. This also proves analyticity of the moments for positive \(t\).

The source's excess kurtosis is the uncentered radial diagnostic

$$
K(t)=\frac{M_4(t)}{2 M_2(t)^2}-1 .
\tag{4}
$$

We use its sign as defined in the source. No change to a centered cumulant or to a tail exponent is made.

## 2. Complete MSD contraction classification

If \(\Omega=0\), (2) gives strict increase. Otherwise set \(\omega=|\Omega|>0\). Equation (1) means that the sign of \(M_2'(t)\) is independent of reset rate \(r\). Indeed its sign is that of \(4D+2v^2 f(t)\), where

$$
f(t)=\int_0^t e^{-ds}\cos(\omega s)\,ds
=\frac{d+e^{-dt}(-d\cos\omega t+\omega\sin\omega t)}
       {d^2+\omega^2}.
\tag{5}
$$

Local minima occur at \(t_k=(3\pi/2+2\pi k)/\omega\), \(k=0,1,\dots\), with values
\((d-\omega e^{-d t_k})/(d^2+\omega^2)\), strictly increasing in \(k\). The local maxima have strictly positive values, and \(f(0)=0\). It follows that the MSD is increasing at all times apart from possible isolated stationary points exactly when

$$
d+\frac{2D(d^2+\omega^2)}{v^2}
\ge \omega e^{-3\pi d/(2\omega)} .
\tag{6}
$$

In the complementary case, each \(k\) for which
\(\omega e^{-d t_k}>d+2D(d^2+\omega^2)/v^2\) contributes exactly one strict contraction interval, between two zeros of \(M_2'\). The intervals are the same at all positive \(r\); their declining magnitudes still depend on \(r\). Equality for a minimum gives a single stationary point rather than an interval of contraction.

## 3. Early sign and the exact final approach of K

The small time expansions from (2)–(3) give
\(m_2(t)=4Dt+v^2t^2+O(t^3)\) and
\(m_4(t)=32D^2t^2+16Dv^2t^3+O(t^4)\). Inserting these in (1), or using the last-age moments, yields

$$
\begin{split}
M_2(t)&=4Dt+(v^2-2Dr)t^2+O(t^3),\\
M_4(t)&=32D^2t^2+(16Dv^2-\tfrac{64}{3}D^2r)t^3+O(t^4),\\
K(t)&=\tfrac r3t+O(t^2).
\end{split}
\tag{7}
$$

Thus positive radial excess kurtosis at sufficiently early positive times is universal under \(D>0,r>0\). The activity cancels from its linear term.

Let \(D_* =D+v^2d/[2(d^2+\Omega^2)]\), the free long-time diffusion coefficient per spatial component. The derivative in (2) gives \(m_2'(t)=4D_*+O(e^{-dt})\) and \(a_2(t)=2t\mathop{\rm Re}(1/q)+O(1)\). In (3), the two sign patterns with nonzero middle index give \(O(1)\) because all three gaps have exponential damping. Each of the four patterns with zero middle index permits direct integration over \(b\). Its leading term is \(t/[(-\lambda_{-\epsilon_1})(-\lambda_{\epsilon_4})]\), with \(O(1)\) error from the outer exponentially damped gaps. All four combinations of the outer indices occur, so summing and multiplying by four gives
\(a_4'(t)=16t[\mathop{\rm Re}(1/q)]^2+O(1)\). The three terms of (2) now combine to give \(m_4'(t)=64D_*^2t+O(1)\).

Using (1) from \(t\) onward consequently gives

$$
\begin{split}
M_2^\infty-M_2(t)&=\frac{4D_*}{r}e^{-rt}+O(e^{-(r+d)t}),\\
M_4^\infty-M_4(t)&=\frac{64D_*^2}{r}t e^{-rt}+O(e^{-rt}),\\
K(t)&=K_\infty-\frac{32D_*^2}{r(M_2^\infty)^2}t e^{-rt}+O(e^{-rt}) .
\end{split}
\tag{8}
$$

Here \(M_2^\infty=4D/r+(2v^2/r)\mathop{\rm Re}[1/(r+q)]>0\). Thus the excess kurtosis eventually approaches its stationary value from below. Differentiating (4) using (1) gives eventual strict increase. In particular the trajectory is eventually negative on the stationary zero-kurtosis boundary. It is positive near zero, real analytic throughout \(t>0\) and eventually of definite sign, so it has only finitely many sign-changing zeros at any one strictly positive physical parameter choice.

## 4. A quantitative family with arbitrarily many changes

Set units \(v=\Omega=1\). Start with the noiseless comparison \(D=d=0\), keeping genuine Poisson resets throughout. The free squared displacement at age \(a\) is \(2(1-\cos a)\), with maximum \(4\) and with period \(P=2\pi\). Let a superscript \(0\) indicate this comparison. Direct integration with the stationary exponential age gives

$$
M_2^{0,\infty}=\frac{2}{1+r^2},\qquad
\frac{M_4^{0,\infty}}{2(M_2^{0,\infty})^2}=C_r
=\frac{3(1+r^2)}{4+r^2}.
\tag{9}
$$

At a whole number of periods \(t=nP>0\) the no-reset atom has zero displacement. Integrating over whole periods yields \(M_j^0(t)=(1-e^{-rt})M_j^{0,\infty}\) for both \(j=2,4\). With \(u=1-e^{-rt}\), the unnormalized sign diagnostic is therefore

$$
M_4^0(t)-2M_2^0(t)^2
=2(M_2^{0,\infty})^2\,u(C_r-u).
\tag{10}
$$

At odd half periods \(t=(n+\tfrac12)P\), the same atom has maximal squared displacement. Thus \(M_2^0(t)\ge4e^{-rt}\), \(M_4^0(t)\le16\), and
\(M_4^0(t)-2M_2^0(t)^2\le16-32e^{-2rt}\).

Take \(c_0=(\log 2)/4\) and consider all these sampling times with \(t\le c_0/r\). At every half period the diagnostic is bounded above by a negative constant. At each whole period, (10) is bounded below by a fixed positive constant times \(r\), uniformly for \(0<r\le1/10\): \(C_r\ge3/4\), \(u\le1-2^{-1/4}\), and \(u\ge e^{-c_0}rt\ge e^{-c_0}2\pi r\). These estimates yield strict alternating signs, through as many as a fixed positive multiple of \(r^{-1}\) whole periods.

The signs persist for strictly positive noise with explicit orders. Couple the free noisy and free noiseless displacements at each age \(a\) with the same underlying BMs and the same reset age. For \(p\le4\),

$$
\|Z^0_{\rm noisy}(a)-Z^0_{\rm noiseless}(a)\|_{L^p}
\le C_p\big(\sqrt{Da}+\sqrt d\,a^{3/2}\big).
\tag{11}
$$

This follows from \(|e^{i(s+\sqrt{2d}B_s)}-e^{is}|\le\sqrt{2d}|B_s|\), Minkowski's inequality and the Brownian moment bound. For all \(t\le c_0/r\) the coupled last age is at most \(c_0/r\). Under the stationary exponential age, the same \(L^4\) estimate is bounded by \(C(\sqrt{D/r}+\sqrt{d/r^3})\) after averaging its age moments. The noiseless displacement is uniformly bounded by \(2\). Moment differences up to fourth order are bounded by a constant times the \(L^4\) displacement difference when that difference is at most one, using \(|x^j-y^j|\le j|x-y|(|x|+|y|)^{j-1}\) and Hölder. The same estimate bounds the absolute error of the sign diagnostic in (10).

Consequently there is an absolute \(\eta>0\) such that taking \(0<D\le\eta r^3\), \(0<d\le\eta r^5\) preserves every strict positive and negative sampled sign for all sufficiently small \(r>0\). The diagnostic error is \(O(\sqrt\eta r)\) and the smaller noiseless margin at the sampled times is at least a constant times \(r\). Equation (9) also gives a uniformly negative stationary diagnostic for small \(r\). Its noise error under the exponential age has the same bound, so the stationary sign remains negative. Starting from the positive early-time sign (7), the trajectory passes between opposite signs on each adjacent sampled interval and eventually settles to the negative stationary sign from below. In particular there are at least \(2\lfloor c_0/(2\pi r)\rfloor\) sign changes for all sufficiently small \(r\) in this positive-noise family.

The cause of the alternating signs in this family is the relative weight of the no-reset atom and the continuous reset ages. At whole rotations the atom has vanishing noiseless radius but the rare reset ages can give radii of order one. At half rotations the same atom carries the maximal noiseless radius. Equation (11) proves that the contrast survives thermal and rotary fluctuations in the actual reset experiment.

## Precedence and reuse

- The source's appendices already solve the moment dynamics via transforms. Equations (1)–(3) use the same moments in a form suited to signs and sharp time limits. The new behavior is the all-parameter MSD criterion and count, the two signed time-endpoint expansions, and the unbounded (but always finite for a fixed noisy system) number of actual transient kurtosis sign changes.
- [Shee, *Exact dynamics and dimensional effects in torque-driven trapped active Brownian particles*](https://doi.org/10.1103/9yjb-kj12) reports damped kurtosis reentries under continuous harmonic confinement. [Patel and coauthors, *Inertia–chirality interplay in active Brownian motion*](https://doi.org/10.1088/1367-2630/ae5f40) study freely rotating inertial particles. Neither supplies the joint-reset age atom, the cutoff \(c_0/r\), or the signed stationary approach for this reset model.
- Reuse: #27375 Eq. (2) and #27388 Eq. (3) both fix the last reset age before taking the desired conditional observable. Here the reset is simultaneous in position and orientation, so both are renewed and the reset atom is exact, yielding the derivative identity (1). The gap-index counting in (3) and completion of a full rotation in (10) are specific to this chiral problem.
