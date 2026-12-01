# Partial-boundary null control can fail without surface diffusion

[Research question card](../../../problems/open-systems/partial-boundary-null-control-can-fail-without-surface-diffusion-698bf0dd-f25.md)

## Original problem

Let T>0, d>0, N≥2, and let Ω⊂R^N be a bounded domain with smooth boundary Γ=∂Ω. For every nonempty relatively open γ⊂⊂Γ and every initial datum (y₀,y₀,Γ)∈L²(Ω)×L²(Γ), consider the dynamic-boundary heat system without surface diffusion: ∂ₜy−dΔy=0 in (0,T)×Ω; ∂ₜy_Γ+d∂_νy=1_γv in (0,T)×Γ; y_Γ=y|_Γ; and (y,y_Γ)|_{t=0}=(y₀,y₀,Γ). Does there exist a boundary control v∈L²((0,T)×γ) such that the corresponding mild solution satisfies y(T)=0 in Ω and y_Γ(T)=0 on Γ? This is known when the boundary equation instead includes the surface-diffusion term −δΔ_Γy_Γ with δ>0.

[Section 4, Open problem 4.1 (The case \delta = 0)](https://arxiv.org/abs/2409.10302v1)

## Result

Partial-boundary null control can fail without surface diffusion.

The localized boundary-control counterpart in Chorfi–Maniar, arXiv:2409.10302v1, Open Problem 4.1 last sentence, refers to Eq. (2.8) and Theorem 2 with the surface diffusion coefficient set to zero. Its arbitrary-positive-time assertion is false. On the unit ball $B\subset\mathbb R^3$ with bulk diffusivity $d>0$, take the nonempty proper cap $\gamma_a=\{\theta\in\partial B:\theta_3>a\}$, $0<a<1$. The system is not null controllable by $L^2$ input restricted to $\gamma_a$ at any time

## Proof and verification

**Scope.** The localized boundary-control counterpart in Chorfi–Maniar, arXiv:2409.10302v1, Open Problem 4.1 last sentence, refers to Eq. (2.8) and Theorem 2 with the surface diffusion coefficient set to zero. Its arbitrary-positive-time assertion is false. On the unit ball $B\subset\mathbb R^3$ with bulk diffusivity $d>0$, take the nonempty proper cap $\gamma_a=\{\theta\in\partial B:\theta_3>a\}$, $0<a<1$. The system is not null controllable by $L^2$ input restricted to $\gamma_a$ at any time

$$
 0<T\le \frac{\log(1/\sqrt{1-a^2})}{d}.
$$

## Reused exact eigenvalue bound

Use the exact Wentzell generator $A(u,u|_{\partial B})=(-\Delta u,\partial_\nu u)$ on $\mathcal H=L^2(B)\oplus L^2(\partial B)$, defined by the energy form $\int_B|\nabla u|^2$ with compatible $H^1$ trace. The controlled equation here is $\dot U+dAU=(0,1_{\gamma_a}v)$.

For any unit real spherical harmonic $Y_\ell$ of degree $\ell\ge1$, there is an eigenpair

$$
 A W_\ell=\xi_\ell W_\ell,\qquad
 W_\ell=(f_\ell(r)Y_\ell(\theta),Y_\ell(\theta)),\qquad
 0<\xi_\ell<\ell,\quad f_\ell(1)=1.
$$

This is the exact mode from the companion distributed-control argument. In brief, solve

$$
 (r^{2\ell+2}h_\xi')'=-\xi r^{2\ell+2}h_\xi,\qquad h_\xi(0)=1
$$

by the regular even series. For $0\le\xi\le\ell$, integration up to a possible first zero gives $0\ge h'_\xi(r)\ge-\xi r/(2\ell+3)$, hence $1\ge h_\xi\ge3/4$, ruling out the zero. The boundary expression
$(\ell-\xi)h_\xi(1)+h_\xi'(1)$ is positive at $\xi=0$ and negative at $\xi=\ell$. Its interior root gives $f_\ell(r)=r^\ell h_{\xi_\ell}(r)/h_{\xi_\ell}(1)$. The angular and radial equations then give $-\Delta(f_\ell Y_\ell)=\xi_\ell f_\ell Y_\ell$ and $\partial_\nu(f_\ell Y_\ell)=\xi_\ell Y_\ell$ on $\partial B$. In this problem the observed component is $Y_\ell$ on $\gamma_a$. The companion's radial attenuation estimate is not involved.

## Exact angular attenuation on the cap

For this control geometry choose

$$
 H_\ell(\theta)=\operatorname{Re}(\theta_1+i\theta_2)^\ell,\qquad
 Y_\ell=\frac{H_\ell}{\|H_\ell\|_{L^2(\partial B)}}.
$$

The polynomial defining $H_\ell$ is homogeneous harmonic: its planar Laplacian vanishes and it is independent of the third variable. In the longitude $\varphi$ and $t=\theta_3$ coordinates on the unit sphere,

$$
 H_\ell=(1-t^2)^{\ell/2}\cos(\ell\varphi),
 \qquad dS=dt\,d\varphi .
$$

The common azimuthal integral is $\pi$. On $|t|\le (2\ell)^{-1/2}$, Bernoulli's inequality gives $(1-t^2)^\ell\ge 1/2$. On the cap substitute $q=1-t^2$, using $t\ge a$. The ratio therefore satisfies

$$
 \|Y_\ell\|_{L^2(\gamma_a)}^2
 =\frac{\displaystyle\int_a^1(1-t^2)^\ell\,dt}
        {\displaystyle\int_{-1}^1(1-t^2)^\ell\,dt}
 \le \frac{\sqrt{2\ell}}{2a(\ell+1)}(1-a^2)^{\ell+1}.
$$

Writing $b=\sqrt{1-a^2}$, this gives
$\|Y_\ell\|_{L^2(\gamma_a)}\le C_a\ell^{-1/4}b^\ell$.
The endpoint polynomial factor is needed when $e^{-dT}=b$.

## An initial datum for which no control exists

Distinct spherical degrees give orthogonal $W_\ell$, and $\|W_\ell\|_\mathcal H\ge1$. Define unit $E_\ell=W_\ell/\|W_\ell\|_\mathcal H$ and let

$$
 U_0=\sum_{j=1}^{\infty}(2^j)^{-1/8}E_{2^j}.
$$

This belongs to $\mathcal H$. If some $v$ drives it to zero, then for $\ell=2^j$, the $E_\ell$ projection of the mild equation at time $T$ gives

$$
 e^{-d\xi_\ell T}\ell^{-1/8}
 =
 \left|\int_0^T e^{-d\xi_\ell(T-t)}
 \langle v(t),(E_\ell)_\Gamma|_{\gamma_a}\rangle_{L^2(\gamma_a)}\,dt\right|
 \le\sqrt T\,\|v\|_{L^2((0,T)\times\gamma_a)}
 C_a\ell^{-1/4}b^\ell .
$$

For the stated $T$, $e^{-d\xi_\ell T}\ge e^{-d\ell T}\ge b^\ell$. This would require $\|v\|_{L^2}\ge (C_a\sqrt T)^{-1}\ell^{1/8}$ for every $\ell=2^j$, which is impossible. For example $d=1$, $a=\sqrt{3}/2$, $T=1/2$ meets the conditions.

## Source and independent scope

The last sentence of Open Problem 4.1 requests the analogous boundary problem. The precise precursor is Eq. (2.8), where the input is confined to a relatively open sub-boundary, and Theorem 2 quantifies over every positive $T$ when $\delta>0$. The witness answers its $\delta=0$ counterpart, for the same dynamic trace coupling and exact local boundary control. It does not concern control on the entire sphere or sufficient control times above the obstruction.

Biccari–Warma's no-surface-diffusion comparison in their Eq. (1.1) acts on the entire $\Gamma$. The published Chorfi–Ismailov–Maniar–Öner Wentzell boundary-control problem is one dimensional and uses a nonhomogeneous Dirichlet input at one endpoint. Neither includes the local boundary operator and high-degree modes tested here. Focused author, title, dynamic-boundary and angular localization searches found no exact same-contract published obstruction. Compared with #21684, the Wentzell branch and its temporal rate are reused. The distinct physical input operator now sees an angularly decaying boundary trace, with no bulk radial integral.

[Chorfi–Maniar Open Problem 4.1, p. 11](https://arxiv.org/pdf/2409.10302v1#page=11). [Boundary Eq. (2.8) and Theorem 2, pp. 5–6](https://arxiv.org/pdf/2409.10302v1#page=5). [Biccari–Warma full boundary input, Eq. (1.1)](https://arxiv.org/pdf/1610.08746v1#page=1). [Chorfi et al. 2026 boundary-control paper](https://doi.org/10.3934/eect.2025058).
