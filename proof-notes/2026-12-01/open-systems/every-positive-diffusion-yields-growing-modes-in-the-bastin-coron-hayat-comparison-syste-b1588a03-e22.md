# Every positive diffusion yields growing modes in the Bastin–Coron–Hayat comparison system

[Research question card](../../../problems/open-systems/every-positive-diffusion-yields-growing-modes-in-the-bastin-coron-hayat-comparison-syste-b1588a03-e22.md)

## Original problem

For eta > 0, consider y_t+y_x-eta y_xx=0 and hat y_t+hat y_x=0 for t>0 and 0<x<1, with y(t,0)=y(t,1)-hat y(t,1), hat y(t,0)=y(t,0), and y_x(t,1)=0. At eta=0, this boundary-coupled transport system is finite-time stable: its solutions vanish for t>=2. For eta>0, let S_eta be the set of complex s for which there is a nonzero temporal mode (y,hat y)=exp(st)(Y(x),H(x)) satisfying these equations and boundary conditions, and set sigma_eta=sup{Re(s):s in S_eta}. Is it true that for every epsilon>0 there exists eta_1>0 such that sigma_eta>-epsilon for every eta in (0,eta_1)?

[Section 6, Comparison with a simpler system](https://arxiv.org/abs/2212.04879v1)

## Result

For every fixed $\eta>0$, the exact §6 system (96) has infinitely many distinct temporal modes with positive real growth rate. In particular $\sigma_\eta>0$ for every $\eta>0$, proving Conjecture 2. There are also modes approaching the imaginary axis from the left. The argument does not exchange the $\eta\to0$ and high-frequency limits.

## Proof and verification

Georges Bastin, Jean-Michel Coron, and Amaury Hayat, [*Diffusion and robustness of boundary feedback stabilization of hyperbolic systems*, §6, Conjecture 2, arXiv:2212.04879v1](https://arxiv.org/pdf/2212.04879v1#page=17), [published author copy, equations (96)–(100)](https://www.ljll.fr/~coron/Documents/2022-Bastin-Coron-Hayat-MCSS.pdf#page=21).

**Scope.** For every fixed \(\eta>0\), the exact §6 system (96) has infinitely many distinct temporal modes with positive real growth rate. In particular \(\sigma_\eta>0\) for every \(\eta>0\), proving Conjecture 2. There are also modes approaching the imaginary axis from the left. The argument does not exchange the \(\eta\to0\) and high-frequency limits.

## Exact dispersion relation at large frequencies

Write a separated solution as \(e^{st}(Y(x),H(x))\). The transport channel satisfies \(H(x)=Y(0)e^{-sx}\). Thus (96c) is \(Y(1)=(1+e^{-s})Y(0)\). For the diffusive channel let
\[
r_\pm(s)=\frac{1\pm\sqrt{1+4\eta s}}{2\eta},
\]
using the square root with positive real part on the upper half-plane. On large positive-imaginary neighborhoods \(r_+\ne0\) and the roots are distinct. The solution with \(Y'(1)=0\), up to its nonzero scalar, is
\[
Y(x)=e^{r_- x}-\frac{r_-}{r_+}e^{r_--r_+}e^{r_+x}.
\]
Direct substitution gives \(\eta Y''-Y'=sY\). Define
\[
P_\eta(s)=\frac{Y(1)}{Y(0)}
=e^{r_-}\frac{1-r_-/r_+}{1-(r_-/r_+)e^{r_--r_+}} .
\]
The denominator is nonzero on the large-frequency discs below. The exact spectral equation there is \(1+e^{-s}-P_\eta(s)=0\), equivalent to the authors' (97) since \(P_\eta(s)\ne0\) there. At any such root the displayed \(Y\) and \(H(x)=Y(0)e^{-sx}\) give an actual nonzero solution of all five equations, with the Neumann condition at the correct boundary.

## A zero near each large odd transport frequency

Fix \(\eta>0\). Set \(z_j=i\omega_j\), \(\omega_j=(2j+1)\pi\), \(D_j=\{|s-z_j|\le1/2\}\) and \(t_j=\sqrt{\omega_j/(2\eta)}\). Uniformly on \(D_j\),
\[
r_\pm(s)=\frac1{2\eta}\pm(1+i)t_j+O_\eta(\omega_j^{-1/2}).
\]
Indeed \(1+4\eta s=4\eta i\omega_j+O_\eta(1)\) and the first-order square-root estimate holds in a fixed relative neighborhood of that ray. It follows that \(r_-/r_+\to-1\), \(e^{r_--r_+}\to0\) uniformly, and
\[
P_\eta(s)=2\exp\!\left(\frac1{2\eta}-(1+i)t_j\right)(1+o_\eta(1))
\qquad(s\in D_j).
\tag{1}
\]
The nonzero leading complex value and uniform multiplicative estimate are important since its modulus itself tends to zero.

Let \(p_j=P_\eta(z_j)\). For \(|\delta|=2|p_j|\) and \(j\) large,
\[
1+e^{-(z_j+\delta)}=1-e^{-\delta}=\delta(1+O(|\delta|)).
\]
There \(P_\eta(z_j+\delta)=p_j(1+o_\eta(1))\), by (1). The modulus of \(1-e^{-\delta}\) is therefore strictly larger than \(|P_\eta(z_j+\delta)|\). Rouché's theorem gives exactly one root \(s_j=z_j+\delta_j\) in the disc \(|\delta|<2|p_j|\) since \(1-e^{-\delta}\) has just one simple zero there. At the root, the same estimates imply
\[
\delta_j=p_j(1+o_\eta(1))
=2e^{1/(2\eta)-t_j}e^{-i t_j}(1+o_\eta(1)).
\tag{2}
\]
The discs for distinct large \(j\) are disjoint.

The sequence \(t_j\) is strictly increasing, unbounded, and has \(t_{j+1}-t_j\to0\). For each large integer \(m\), take the first index at which \(t_j\) reaches \(2\pi m\). The overshoot tends to zero. Along those indices \(\cos t_j\to1\), so (2) gives \(\Re \delta_j>0\). Taking first crossings of \((2m+1)\pi\) gives \(\Re\delta_j<0\) instead. This proves the claims for every fixed positive diffusivity. Each growing mode has smooth spatial profiles on the closed interval and yields real growing solutions by conjugate pairing.

## Scope and closest later work

The exact §6 alternative system keeps the second transport channel inviscid, with direct unit-gain return after one transit. High-frequency attenuation in the diffusive path leaves the odd transport frequencies as the leading zeros; the rotating complex correction determines the sign. The baseline elsewhere in the same paper has different feedback. The same authors' [Automatica 173 (2025), 112048](https://perso.uclouvain.be/georges.bastin/paper114.pdf) uses a different coupled fluid model and a \(-\log 2\) stable spectral asymptote. The [2026 author preprint on observer-controller robustness](https://perso.uclouvain.be/georges.bastin/paper115.pdf) addresses velocity robustness for hyperbolic feedback; [the 2026 fourth-order diffusion paper](https://arxiv.org/abs/2611.05845) mentions the simpler destabilizing example in its introduction while pursuing a different stabilizing fourth-order transfer-function result. The original Conjecture 2 is retained in the journal text. Exact Conjecture-2/title, author pages, arXiv and GitHub/Lean searches did not locate the all-\(\eta\) root/sign result. The original numerical spectrum does not establish the high-frequency zero count or the signed subsequences.
