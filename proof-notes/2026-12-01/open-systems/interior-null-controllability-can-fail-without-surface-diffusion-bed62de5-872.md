# Interior null controllability can fail without surface diffusion

[Research question card](../../../problems/open-systems/interior-null-controllability-can-fail-without-surface-diffusion-bed62de5-872.md)

## Original problem

Let T>0, let Omega be a bounded smooth domain in R^N with N>=2 and boundary Gamma=partial Omega, and let omega be any nonempty open set with closure(omega) contained in Omega. For every initial datum (y_0,y_{0,Gamma}) in L^2(Omega) x L^2(Gamma), does there exist a distributed control v in L^2((0,T)xomega) such that the solution of partial_t y-Delta y=1_omega v in (0,T)xOmega, partial_t y_Gamma+partial_nu y=0 on (0,T)xGamma, y_Gamma=y|_Gamma on (0,T)xGamma, and (y,y_Gamma)|_{t=0}=(y_0,y_{0,Gamma}), satisfies y(T)=0 in Omega and y_Gamma(T)=0 on Gamma? This is the no-surface-diffusion analogue of the established delta>0 result and is known for this system when N=1.

[Section 4, Open problem 4.1 (The case \delta = 0)](https://arxiv.org/abs/2409.10302v1)

## Result

The distributed null-controllability question in Chorfi–Maniar, arXiv:2409.10302v1, Open Problem 4.1 and Eq. (4.1), has a negative answer. In every dimension $N\ge2$, take the unit ball $B\subset\mathbb R^N$. For every $0<r_0<1$, every nonempty observation region $\omega\subseteq B(0,r_0)$, and every $0<T\le\log(1/r_0)$, there is an initial state in $L^2(B)\oplus L^2(\partial B)$ that no distributed $L^2$ control on $(0,T)\times\omega$ can drive to zero.

## Proof and verification

**Scope.** The distributed null-controllability question in Chorfi–Maniar, arXiv:2409.10302v1, Open Problem 4.1 and Eq. (4.1), has a negative answer. In every dimension \(N\ge2\), take the unit ball \(B\subset\mathbb R^N\). For every \(0<r_0<1\), every nonempty observation region \(\omega\subseteq B(0,r_0)\), and every \(0<T\le\log(1/r_0)\), there is an initial state in \(L^2(B)\oplus L^2(\partial B)\) that no distributed \(L^2\) control on \((0,T)\times\omega\) can drive to zero.

## Exact bulk and boundary eigenmodes

The state space is \(\mathcal H=L^2(B)\oplus L^2(\partial B)\). The nonnegative Wentzell generator \(A\) is the operator of the closed form

$$
 \mathfrak a((u,u_\Gamma),(v,v_\Gamma))
 =\int_B \nabla u\cdot\nabla v,\qquad
 \mathcal V=\{(u,\operatorname{Tr}u):u\in H^1(B)\}.
$$

Here the form is written for real states. The trace estimate proves closedness and smooth thin boundary layers plus compactly supported smooth bulk approximations give density in \(\mathcal H\). Integration by parts on smooth compatible pairs gives

$$
 A(u,u|_{\partial B})=(-\Delta u,\partial_\nu u).
$$

The controlled dynamics in Eq. (4.1) is therefore
\(\dot U+AU=(1_\omega v,0)\).

For each integer \(\ell\ge1\), fix a real spherical harmonic \(Y_\ell\) of degree \(\ell\) with \(\|Y_\ell\|_{L^2(\partial B)}=1\). The full eigenproblem for \(u(r,\theta)=r^\ell h(r)Y_\ell(\theta)\) and eigenvalue \(\xi\) reads

$$
 (r^{2\ell+N-1}h'(r))'=-\xi r^{2\ell+N-1}h(r),\qquad
 (\ell-\xi)h(1)+h'(1)=0.
$$

For each \(\xi\in[0,\ell]\), let \(h=h_\xi\) be the regular solution normalized by \(h(0)=1\). The even power series has coefficients

$$
 h_\xi(r)=\sum_{j\ge0} c_j r^{2j},\quad
 c_0=1,\qquad c_{j+1}=-\frac{\xi c_j}{2(j+1)(2\ell+N+2j)}.
$$

It is entire in \(r\), continuous with its derivative in \(\xi\) on the stated interval, and gives a smooth \(u\) at the ball center because \(r^\ell Y_\ell\) is a homogeneous harmonic polynomial. While \(h_\xi\) is positive, the integrated equation implies

$$
 h_\xi'(r)=-\xi r^{-(2\ell+N-1)}
           \int_0^r s^{2\ell+N-1}h_\xi(s)\,ds\le0.
$$

Then \(h_\xi\le1\) and \(h_\xi'(r)\ge-\xi r/(2\ell+N)\). Thus \(h_\xi(r)\ge1-\xi r^2/[2(2\ell+N)]\ge3/4\) for \(r\le1\); this excludes a first zero and gives the bounds throughout \([0,1]\). At \(\xi=0\), the boundary left side \((\ell-\xi)h_\xi(1)+h_\xi'(1)\) is \(\ell>0\). At \(\xi=\ell\), it is \(h_\ell'(1)<0\). Continuity yields an exact eigenvalue \(\xi_\ell\in(0,\ell)\).

Set

$$
 f_\ell(r)=r^\ell h_{\xi_\ell}(r)/h_{\xi_\ell}(1),\qquad
 W_\ell=(f_\ell Y_\ell,Y_\ell).
$$

These satisfy \(AW_\ell=\xi_\ell W_\ell\), \(f_\ell(1)=1\), \(0\le f_\ell(r)\le (4/3) r^\ell\), and \(\|W_\ell\|_\mathcal H\ge1\). Harmonics of distinct degrees are orthogonal, so \(E_\ell=W_\ell/\|W_\ell\|_\mathcal H\) is an orthonormal sequence even if some eigenvalues coincide.

## Failure at and below the stated time

Use the concrete initial datum

$$
 U_0=\sum_{j=1}^\infty (2^j)^{-1/4} E_{2^j}\in\mathcal H .
$$

The coefficients are square summable. For any mild solution with \(U(T)=0\), projection onto \(E_\ell\), \(\ell=2^j\), gives

$$
 e^{-\xi_\ell T}\ell^{-1/4}
 =
 \left|\int_0^T e^{-\xi_\ell(T-t)}
    \left\langle v(t),\, (E_\ell)_{\mathrm{bulk}}|_\omega\right\rangle_{L^2(\omega)}
    dt\right|.
$$

The right side is at most

$$
 \sqrt{T}\|v\|_{L^2((0,T)\times\omega)}
 \frac{4}{3}\frac{r_0^{\ell+N/2}}{\sqrt{2\ell+N}} .
$$

This follows by Cauchy–Schwarz and the radial integral of \(r^{2\ell}\) on the larger ball of radius \(r_0\). Since \(\xi_\ell<\ell\) and \(e^{-\ell T}\ge r_0^\ell\) in the range claimed, the necessary control norm is at least

$$
  \frac{3}{4\sqrt T}\,r_0^{-N/2}\,\sqrt{2\ell+N}\,\ell^{-1/4},
$$

which diverges as \(j\to\infty\). Thus even this one admissible initial state is impossible to control. A concrete instance is \(N=2\), \(\omega=B(0,1/2)\), \(T=1/2\).

## Relation to earlier results

Chorfi–Maniar state the open question for \(N\ge2\) and \(\delta=0\), with source only in the bulk, and explicitly expect distributed null controllability to persist. The construction imposes exactly their trace relation and dynamic equation on the boundary. The observation is strictly interior. The proof yields a necessary time on balls and does not identify whether null controllability resumes at larger time. The adjoining question about controls supported on a portion of the boundary has a different observation operator.

Biccari–Warma's general dynamic boundary controllability preprint places its control directly in the equation on \(\Gamma\), including when \(\delta=0\). Its discussion of distributed controllability cites the positive-surface-diffusion case. The one-dimensional Wentzell boundary-control theorem of Chorfi–Ismailov–Maniar–Öner lacks the high angular modes used here. The cited higher-dimensional distributed results use positive surface diffusion. Focused title, author and angular localization searches found no directly equivalent published interior obstruction for Eq. (4.1).

[Original Open Problem 4.1 and Eq. (4.1), p. 11](https://arxiv.org/pdf/2409.10302v1#page=11). [Biccari–Warma, arXiv:1610.08746v1 pp. 1–2](https://arxiv.org/pdf/1610.08746v1). [Chorfi–Ismailov–Maniar–Öner, boundary control in one space dimension](https://doi.org/10.3934/eect.2025058). [Maniar–Meyries–Schnaubelt, reactive-diffusive boundary conditions](https://www.aimsciences.org/article/exportPdf?id=870b2834-c45c-4831-a84d-0f6fc9cce6db).
