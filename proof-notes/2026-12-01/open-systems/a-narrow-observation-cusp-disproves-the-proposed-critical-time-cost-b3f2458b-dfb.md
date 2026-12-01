# A narrow observation cusp disproves the proposed critical-time cost

[Research question card](../../../problems/open-systems/a-narrow-observation-cusp-disproves-the-proposed-critical-time-cost-b3f2458b-dfb.md)

## Original problem

Let d≥2, ṡd≥1, R>0, let B_R⊂R^d be the open ball centered at 0 of radius R, and let ṡΩ⊂R^ṡd be a smooth bounded open set. For each nonempty open set ω⊂B_R, set Ω=B_R×ṡΩ and T*=inf_{x∈ω}||x||²/(2d). Consider every solution y∈C⁰([0,T];L²(Ω)) with initial datum y(0)=y₀∈L²(Ω) of ∂_t y−Δ_x y−||x||²Δ_ṡx y=0 in (0,T)×B_R×ṡΩ, with y=0 on (0,T)×∂B_R×ṡΩ. Is it true that there exists c>0 such that, for every T>T* and every such solution y, ∫_{B_R×ṡΩ}|y(T)|² ≤ exp(c/(T−T*))∫_0^T∫_{ω×ṡΩ}|y|²? This would sharpen the proved complete-annulus estimate exp(c_β/(T−T*)^β) for every β>1, for which β=1 is not available because c_β→∞ as β→1.

[Section 4.2, Blow-up in the observability cost as T -> T^*](https://arxiv.org/abs/2604.01419v1)

## Result

A narrow observation cusp disproves the proposed critical-time cost.

For any $d\ge2$, $R>0$, smooth bounded transverse domain $\widetilde\Omega$, inner radius $0<r<R$, and $p>1$, there is a fixed connected open set $\omega\subset B_R$ with $\inf_{\omega}|x|=r$ and a sequence $T_j\downarrow T^*=r^2/(2d)$ on which the squared observability cost is at least $\exp[c_p(T_j-T^*)^{-p}]$, for some $c_p>0$.

## Proof and verification

**Scope.** For any \(d\ge2\), \(R>0\), smooth bounded transverse domain \(\widetilde\Omega\), inner radius \(0<r<R\), and \(p>1\), there is a fixed connected open set \(\omega\subset B_R\) with \(\inf_{\omega}|x|=r\) and a sequence \(T_j\downarrow T^*=r^2/(2d)\) on which the squared observability cost is at least \(\exp[c_p(T_j-T^*)^{-p}]\), for some \(c_p>0\).

This disproves the conjecture of [Dardé–Trabut, arXiv:2604.01419v1, §4.2](https://arxiv.org/html/2604.01419v1#S4.SS2). It asks for every nonempty open \(\omega\) for a bound of the form \(\exp[C/(T-T^*)]\) multiplying the observation's squared spacetime norm. The paper's annular estimates assume a fixed nonempty angular cap at every radius. The open set used here has angular size tending to zero at its inner radius.

## The exact Dirichlet ground mode

Let \(G_\mu=-\Delta+\mu^2|x|^2\) on the ball \(B_R\) with zero Dirichlet boundary, and let its lowest eigenvalue be \(\nu_\mu=d\mu+\delta_\mu\). The free-space oscillator ground-state identity gives \(\delta_\mu\ge0\). Set \(g_\mu(x)=e^{-\mu|x|^2/2}\) and choose a fixed smooth cut-off \(\chi\) supported in \(B_R\), with value \(1\) around \(0\). The Rayleigh quotient for \(\chi g_\mu\) satisfies
\[
\nu_\mu-d\mu
\le \frac{\int_{B_R}g_\mu^2|\nabla\chi|^2\,dx}{\int_{B_R}g_\mu^2\chi^2\,dx}.
\]
Indeed, \((-\Delta+\mu^2|x|^2)g_\mu=d\mu g_\mu\), and integration by parts after multiplication by \(\chi^2g_\mu\) gives the identity for the quotient. The numerator is exponentially small in \(\mu\) since \(\nabla\chi\) vanishes near \(0\), and the denominator is bounded below by a constant times \(\mu^{-d/2}\) for large \(\mu\). Thus \(\delta_\mu=O(e^{-c\mu})\) for some \(c>0\), allowing a fixed decrease of \(c\) to absorb the power of \(\mu\).

The positive first eigenfunction can be chosen radial and with value \(1\) at the origin. Radiality follows from rotational invariance and simplicity of the first eigenvalue. Write \(f_\mu(\rho)=e^{-\mu\rho^2/2}h_\mu(\rho)\), where \(\rho=|x|\). Then \(h_\mu(0)=1\), \(h_\mu'(0)=0\), \(h_\mu(R)=0\), and \(h_\mu>0\) on \([0,R)\). Direct substitution into the radial equation gives
\[
(\rho^{d-1}e^{-\mu\rho^2}h_\mu'(\rho))'
=-\delta_\mu \rho^{d-1}e^{-\mu\rho^2}h_\mu(\rho).
\]
Integration from \(0\) gives \(h_\mu'\le0\) and consequently \(0<h_\mu\le1\) on the open ball. For \(0<\rho\le\mu^{-1/2}\) and large \(\mu\), the same integral identity gives
\[
-h_\mu'(\rho)
\le \delta_\mu e^{\mu\rho^2}\rho^{1-d}\int_0^\rho s^{d-1}\,ds
\le e\delta_\mu\rho/d.
\]
It follows that \(h_\mu\ge1/2\) there for sufficiently large \(\mu\). In particular
\[
0<f_\mu(\rho)\le e^{-\mu\rho^2/2}\quad(0\le\rho<R),
\qquad \|f_\mu\|_{L^2(B_R)}^2\ge c_0\mu^{-d/2}.
\]

## The angular width and the critical-time cost

Fix \(b\in(0,R^2-r^2)\), a unit vector \(e_1\), and define the connected open set
\[
\omega=\left\{\rho\theta:\theta\in\mathbb S^{d-1},\
0<s=\rho^2-r^2<b,\quad |\theta-e_1|<e^{-s^{-p}}\right\}.
\]
Its angular cap at \(s\) has surface measure at most \(C_d e^{-(d-1)s^{-p}}\le C_d e^{-s^{-p}}\). This follows by integrating the spherical volume element over cap angle at most \(2\arcsin(e^{-s^{-p}}/2)\le C e^{-s^{-p}}\). The change from \(\rho\) to \(s\) has a bounded volume density on \(r<\rho<\sqrt{r^2+b}\). Minimizing \(\mu s+s^{-p}\) over \(s>0\) gives the lower bound \(A_p\mu^{p/(p+1)}\), with \(A_p=p^{1/(p+1)}+p^{-p/(p+1)}>0\). Hence
\[
\int_{\omega}|f_\mu|^2\,dx
\le C e^{-\mu r^2} \int_0^b e^{-\mu s-s^{-p}}\,ds
\le C' e^{-\mu r^2-A_p\mu^{p/(p+1)}}.
\]

Let \(\mu_j^2\to\infty\) be transverse Dirichlet Laplace eigenvalues on \(\widetilde\Omega\) with unit \(L^2\) eigenfunctions \(\psi_j\). Then the single exact mode
\[
y_j(t,x,\widetilde x)=e^{-\nu_{\mu_j}t}f_{\mu_j}(|x|)\psi_j(\widetilde x)
\]
satisfies the equation and both Dirichlet conditions in the source. For each \(T>0\), the ratio of the squared observation to the squared terminal mass is
\[
\begin{aligned}
Q_j(T)&=\frac{1-e^{-2\nu_{\mu_j}T}}{2\nu_{\mu_j}}\,
e^{2\nu_{\mu_j}T}\,
\frac{\int_\omega|f_{\mu_j}|^2}{\int_{B_R}|f_{\mu_j}|^2}\\
&\le C\mu_j^{d/2-1}
\exp\!\left(2d\mu_j(T-T^*)-A_p\mu_j^{p/(p+1)}
+2\delta_{\mu_j}T\right).
\end{aligned}
\]
Take \(T_j=T^*+A_p\mu_j^{-1/(p+1)}/(4d)\). The two leading terms in the exponent combine to \(-A_p\mu_j^{p/(p+1)}/2\), while \(2\delta_{\mu_j}T_j\) tends to zero. The power prefactor can be absorbed into the negative exponential. For sufficiently large \(j\),
\[
-\log Q_j(T_j)\ \ge\ C_p (T_j-T^*)^{-p}
\]
with \(C_p>0\). The least constant of the squared inequality is at least \(1/Q_j(T_j)\), so any fixed \(C\) in the conjecture's \(\exp[C/(T-T^*)]\) fails as \(j\to\infty\). The open set is chosen once and is independent of \(T_j\).

## Source boundary

The source's §4.1 already uses a transverse eigenfunction times a first Dirichlet oscillator mode to obtain non-observability below the critical time. The calculation here keeps the radial Gaussian bound inside the actual observation integral and estimates its angular width. The new exponential penalty \(A_p\mu^{p/(p+1)}\) is sublinear in \(\mu\), so it does not affect the source's critical time. It forces a faster cost blow-up along \(T_j\downarrow T^*\). Searches by authors, source identifier, critical-time cost and shrinking/cusp geometry did not identify a same-contract precedent. The \(\beta=1\) question restricted to a complete fixed annulus is a separate remaining case.
