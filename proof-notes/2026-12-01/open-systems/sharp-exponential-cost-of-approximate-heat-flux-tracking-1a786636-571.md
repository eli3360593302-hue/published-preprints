# Sharp exponential cost of approximate heat flux tracking

[Research question card](../../../problems/open-systems/sharp-exponential-cost-of-approximate-heat-flux-tracking-1a786636-571.md)

## Original problem

Determine if the same uniform-in-time approximate boundary heat flux tracking cost can improve from exp(C epsilon^(-1/s)), all s<1, to exp(C epsilon^(-1)) or exp(C epsilon^(-1/2)).

One-dimensional interval (0,L), zero initial state, actual Dirichlet input v at x=L, zero Dirichlet at x=0, measured positive-coordinate derivative at x=0, W^{1,infty} target with w(0)=0. Approximation and control both in C([0,T]) with uniform target-normalized bounds. No input before t=0; includes earliest time.

[Bárcena-Petisco–Zuazua IEEE TAC 10.1109/TAC.2024.3476174, §V Optimality on the cost of approximate controllability; arXiv:2310.00314v3 p.6 and §IV Thm IV.1 (21)–(24)](https://arxiv.org/pdf/2310.00314v3#page=6)

## Result

The one-dimensional Dirichlet heat system on every interval $(0,L)$ and every fixed time $T>0$, with zero initial state, actual Dirichlet actuation at $x=L$, zero Dirichlet data and flux measurement at $x=0$, and every Lipschitz target vanishing at time zero. Both the error and the control cost use the uniform time norm. The upper construction is causal and its control is continuous and flat at time zero.

## Proof and verification

**Scope.** The one-dimensional Dirichlet heat system on every interval \((0,L)\) and every fixed time \(T>0\), with zero initial state, actual Dirichlet actuation at \(x=L\), zero Dirichlet data and flux measurement at \(x=0\), and every Lipschitz target vanishing at time zero. Both the error and the control cost use the uniform time norm. The upper construction is causal and its control is continuous and flat at time zero.

**Original question.** The “Optimality on the cost of approximate controllability” item in Bárcena-Petisco–Zuazua §V asks if the bound in Theorem IV.1 can be sharpened to \(\exp(C\varepsilon^{-1})\) or \(\exp(C\varepsilon^{-1/2})\). The estimate with exponent \(1\) holds, and exponent \(1/2\) is impossible. The lower bound uses a fixed target and arises at times of order \(\varepsilon\). [Latest author arXiv version, §IV (21)–(24) and §V](https://arxiv.org/pdf/2310.00314v3#page=6), [published DOI](https://doi.org/10.1109/TAC.2024.3476174).

## 1. Statement

For \(L,T>0\), put

$$
y_t=y_{xx},\qquad y(t,0)=0,\qquad y(t,L)=v(t),\qquad y(0,x)=0.
$$

Given \(w\in W^{1,\infty}(0,T)\) with \(w(0)=0\), set \(M=\|w\|_{W^{1,\infty}}\). For every \(\varepsilon>0\) there is a real \(v\in C([0,T])\) such that

$$
\|y_x(\,\cdot\,,0)-w\|_{C([0,T])}\le\varepsilon,\qquad
\|v\|_{C([0,T])}\le C M\exp(CM/\varepsilon). \tag{1}
$$

Here \(C\) depends only on \(L,T\). For the fixed target \(w(t)=t\), write \(\mathcal C_\varepsilon\) for the infimal norm of an admissible continuous control. Then

$$
\liminf_{\varepsilon\downarrow0}\varepsilon\log \mathcal C_\varepsilon
\ \ge\ L^2/4. \tag{2}
$$

In particular no uniform cost bound with a power below \(1\) in the exponent can hold on the source target class.

## 2. A causal smoother whose mean pays the error

Extend \(w\) to a compactly supported real Lipschitz function \(W\) on the line. Set \(W=0\) for negative times, keep \(w\) on \([0,T]\), taper linearly from \(w(T)\) to zero on \([T,2T]\), and set zero thereafter. Since \(w(0)=0\), 

$$
\operatorname{Lip}(W)\le\|w'\|_\infty,\qquad
\|W\|_1\le 2TM.
$$

Choose a fixed \(a>L\), for example \(a=2L\), and \(\beta>0\). Use the nonnegative causal kernel

$$
\rho_\beta(t)=
\mathbf 1_{t>0}\,\frac{a}{2\sqrt{\pi}\,t^{3/2}}
\exp\!\left(-\frac{a^2}{4t}-\beta t+a\sqrt\beta\right).
$$

Using the principal square root, its Laplace transform for \(\Re s\ge0\) is

$$
\mathcal L\rho_\beta(s)=\exp(a\sqrt\beta-a\sqrt{s+\beta}).
\tag{3}
$$

For completeness the untempered density has transform \(e^{-a\sqrt{s}}\) for \(\Re s>0\). Indeed the Laplace transform of the full-line heat kernel \((4\pi t)^{-1/2}e^{-a^2/(4t)}\) is the decaying Green function \(e^{-|a|\sqrt{s}}/(2\sqrt{s})\) for \(s-\partial_{aa}\), verified by the unit derivative jump at zero. Differentiating by \(-2\partial_a\) on \(a>0\) gives the stated density and its transform. Replacing \(s\) by \(s+\beta\) gives (3).

The kernel has integral one and first moment \(a/(2\sqrt\beta)\), by (3) at zero and its derivative. For all \(t\), Lipschitz continuity and positivity give

$$
|(\rho_\beta*W)(t)-W(t)|
\le \operatorname{Lip}(W)\frac{a}{2\sqrt\beta}. \tag{4}
$$

When \(M>0\) take \(\sqrt\beta=aM/(2\varepsilon)\), so the right side is at most \(\varepsilon\). The zero target uses zero control.

## 3. Exact realization of the smoothed flux

Write \(\mathcal L W(s)=\int_0^{2T}e^{-st}W(t)\,dt\). For \(x\in[0,L]\) define

$$
Q(s,x)=
\frac{\sinh(x\sqrt{s})}{\sqrt{s}}\,
e^{a\sqrt\beta-a\sqrt{s+\beta}}\mathcal LW(s).
\tag{5}
$$

The first factor has an entire extension in \(s\), including the value \(x\) at zero. It solves \(Q_{xx}=sQ\) up to the other factors, is zero at \(x=0\), and its \(x\)-derivative is \(1\) there. Thus (5) is the sidewise heat solution multiplier for this target.

For every \(s\) in the closed right half-plane, the real part of \(\sqrt{s+\beta}\) is at least that of \(\sqrt{s}\). Also \(\Re\sqrt{s}\ge\sqrt{|s|/2}\). One can see both from \(\Re\sqrt{\sigma+i\omega}=\sqrt{(\sqrt{\sigma^2+\omega^2}+\sigma)/2}\) for \(\sigma\ge0\). The representation \(\sinh(x\sqrt{s})/\sqrt{s}=\int_0^x\cosh(u\sqrt{s})du\) gives

$$
|Q(s,x)|\le L\|W\|_1 e^{a\sqrt\beta}
\exp\bigl(-(a-L)\sqrt{|s|/2}\bigr). \tag{6}
$$

The same bound with a fixed polynomial prefactor holds for each fixed number of \(x\)-derivatives and \(s\)-multiplications. In particular define

$$
y(t,x)=\frac1{2\pi}\int_{\mathbb R}e^{i\omega t} Q(i\omega,x)\,d\omega,
\qquad v(t)=y(t,L). \tag{7}
$$

The integral and all fixed-order differentiated integrals converge absolutely and uniformly in \(x\), locally uniformly in \(t\). The conjugate symmetry of (5) makes \(y,v\) real. For \(t<0\), shift the contour to \(\Re s=R>0\) using analyticity of (5). For fixed \(R\) the horizontal sides vanish as \(|\Im s|\to\infty\) by (6). On the vertical line \(\Re s=R\), (6) also bounds the absolute integral by \(C\|W\|_1 e^{a\sqrt\beta}e^{Rt}\), since \(|R+i\omega|\ge|\omega|\). Let \(R\to\infty\). Thus \(y=0\) for \(t<0\), and by smoothness \(y(0,\cdot)=0\) and \(v\) is flat there. Differentiation in (7) gives \(y_t=y_{xx}\), the left boundary is zero, and \(y(t,L)=v(t)\). This is precisely the physical solution by uniqueness of the Dirichlet heat initial-boundary problem on \([0,T]\). Differentiating at \(x=0\) gives the Fourier transform of \(\rho_\beta*W\) by (3). Fourier inversion identifies the actual flux with that convolution. Formula (4) now gives the requested uniform accuracy.

Finally (6)–(7) give \(\|v\|_\infty\le C\|W\|_1 e^{a\sqrt\beta}\), which is (1) with the indicated \(\beta\). Although the compact extension made the transform convenient, causality of the same right-half-plane multiplier with \(\mathcal LW\) removed shows it defines a kernel vanishing for \(t<0\). Indeed (6) and the same contour proof hold for that multiplier with \(\|W\|_1\) replaced by \(1\); Fourier inversion and Fubini with the compact \(W\) identify (7) with convolution by this kernel. The restriction of \(v\) to \([0,t]\) therefore uses only \(W\) on \([0,t]\).

## 4. Delay across the interval forces the inverse-error exponent

For sufficiently small positive \(t\), the elementary barrier

$$
b(t,x)=\operatorname{erfc}\left(\frac{L-x}{2\sqrt t}\right)
-\operatorname{erfc}\left(\frac{L+x}{2\sqrt t}\right)
$$

is a nonnegative heat solution on \((0,L)\) with \(b(t,0)=0\), \(b(t,L)\ge1/2\), and

$$
b_x(t,0)=2(\pi t)^{-1/2}e^{-L^2/(4t)}.
$$

Fix \(N=\|v\|_{C([0,T])}\). For small \(t_0>0\) with \(t_0<T\), compare \(\pm y\) to \(2N b(t+\eta,x)\) on \(0\le t\le t_0\), with \(\eta>0\) small. The shifted barrier is positive at the initial time, satisfies the same left boundary data, and dominates both boundary inputs at \(x=L\). For compatible smooth inputs the classical heat maximum principle gives the comparison. For an arbitrary continuous input, take smooth approximants with the same sup bound, vanishing near time zero and converging in \(L^2(0,T)\). The Dirichlet transposition map is bounded to \(L^2_{t,x}\): for backward heat with body forcing in \(L^2_{t,x}\), zero boundary and zero final value, \(p\in L^2_tH^2_x\) by maximal regularity, so its endpoint derivative is in \(L^2_t\) and can be paired with the boundary input. Thus the pointwise comparison passes almost everywhere by \(L^2\) convergence and holds in the continuous interior representative for positive times. The compared functions agree at \(x=0\). Divide the pointwise inequality by \(x\) and pass to \(x\downarrow0\), then \(\eta\downarrow0\), to obtain

$$
|y_x(t,0)|\le 4N(\pi t)^{-1/2}e^{-L^2/(4t)}\qquad(0<t\le t_0).
\tag{8}
$$

Smoothness at the unactuated endpoint for positive times, or the original definition of a tracked flux, gives the derivative used in (8). Complex controls cannot improve the lower bound, as taking their real part preserves target accuracy and can only decrease their uniform norm.

For \(w(t)=t\) and any fixed \(\delta>0\), let \(t=(1+\delta)\varepsilon<t_0\). Accuracy gives \(y_x(t,0)\ge\delta\varepsilon\). By (8), every admissible control costs at least

$$
N\ge c_\delta \varepsilon^{3/2}
\exp\left(\frac{L^2}{4(1+\delta)\varepsilon}\right).
$$

Take the infimum and then the logarithmic lower limit. Sending \(\delta\downarrow0\) proves (2). This rules out the square-root exponent even for one fixed admissible target. The proof determines the optimal power of \(\varepsilon^{-1}\) in the exponent and does not require the exact leading constant of the optimal cost.

## 5. Relation to earlier work

The transfer factor \(\sinh(x\sqrt{s})/\sqrt{s}\) is the Laplace version of the source's flatness series (25). The new part is the one-sided positively normalized tilt \(e^{a\sqrt\beta-a\sqrt{s+\beta}}\), which couples a time delay of order \(\beta^{-1/2}\) to a physically implementable inversion cost of order \(\exp(C\sqrt\beta)\). This obtains the stated endpoint exponent in the same initial-boundary problem and the same control norm. [Original flatness series and bound](https://arxiv.org/pdf/2310.00314v3#page=4).

Davron–Lissy characterize exact \(L^2\) output tracking through Gevrey and endpoint compatibility, in particular for the Neumann-to-Dirichlet model. Their characterization does not supply the present uniform \(C\)-cost of approximating every Lipschitz output in the Dirichlet-to-flux problem. Apraiz–Bárcena-Petisco–Muñoz-Matute study moving interior observations and cite the source estimate, without closing this endpoint cost. Sideways heat inverse-problem regularization work such as Yao–Luo–Sun treats noisy-data reconstruction and different penalties, without imposing this zero-initial causal implementation and sup-norm tracking cost. [Davron–Lissy](https://arxiv.org/abs/2511.07326), [Apraiz–Bárcena-Petisco–Muñoz-Matute](https://arxiv.org/abs/2603.28449), [Yao–Luo–Sun](https://doi.org/10.3934/cac.2026016).
