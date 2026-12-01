# First eigenvalues with harmonic conductivity can fail quasiconcavity

[Research question card](../../../problems/open-systems/first-eigenvalues-with-harmonic-conductivity-can-fail-quasiconcavity-4c86bf6a-4bf.md)

## Original problem

Let Ω ⊂ R^N be a regular bounded open set, let 0 < γ < |Ω|, and set ad*_γ = {θ ∈ L∞(Ω) : 0 ≤ θ ≤ 1 a.e. in Ω and ∫_Ω θ dx = γ}. For 0 < c₁ < c₂ define c⁻(θ) = ((1−θ)/c₁ + θ/c₂)⁻¹. First, for 0 < ρ₁ < ρ₂ and ρ(θ) = ρ₁ + (ρ₂−ρ₁)θ, consider λ_both(θ) = inf_{u ∈ H_0^1(Ω)\{0}} [∫_Ω c⁻(θ)|∇u|² dx]/[∫_Ω ρ(θ)u² dx]. Second, with density constant ρ₁ = ρ₂ = 1, consider λ_num(θ) = inf_{u ∈ H_0^1(Ω)\{0}} [∫_Ω c⁻(θ)|∇u|² dx]/[∫_Ω u² dx]. Is each of λ_both and λ_num genuinely non-pseudo-concave on ad*_γ in the paper's sense—namely, does neither admit a locally Lipschitz pseudo-concave extension to any open convex neighborhood of ad*_γ in L∞(Ω), where pseudo-concavity means that f(θ) < f(θ′) implies ⟨g,θ′−θ⟩ > 0 for every Clarke subgradient g ∈ ∂f(θ)?

[Section 3.2, Table 1](https://arxiv.org/abs/2503.02391v3)

## Result

Thus the midpoint defect is strict whenever $b<5a$. For an explicit instance with density and conductivity both varying, take $c_1=\rho_1=1$, $c_2=\rho_2=2$, and $\theta_*=1/2$. Then $a=b=2/3$, and the coefficient in (1) is $8/27$. This supplies a counterexample with both contrasts strictly positive. In the constant-density case (1) gives the positive coefficient $5a^2/12$ for every strictly positive conductivity contrast.

## Proof and verification

**Scope.** 对 Nishioka v3 Eqs. (34) 和 (36) 两种谐调电导特征值，均给出合法的连通光滑一维域、两个同体积分数端点和严格下降的中点。常密度时适用于一维区间上的任意严格电导对比和任意内部体积分数；密度也变化时，给出严格正的对比实例和一个显式充分范围。结论排除这些实例上任何原定义下的伪凹延拓。

## 1. Exact objects and result

[Nishioka, arXiv:2503.02391v3, Definition 3 and §§3.3.1–3.3.2, Eqs. (30), (34), (36)](https://arxiv.org/pdf/2503.02391v3#page=10) treats two Rayleigh minima with the harmonic coefficient \(c^-(\theta)\) in the numerator. One has mass coefficient \(\rho_1+(\rho_2-\rho_1)\theta\) and the other has unit mass coefficient. The v3 text says the pseudo-concavity theorem does not imply the first case and gives a qualitative negative expectation for the second. The closely corresponding v2 §§3.2.1–3.2.2 and Table 1 discuss the two negative cases. The exact question here is whether there is a genuine obstruction to pseudo-concavity for either class, as opposed to a limitation of the sufficient theorem.

We exhibit the obstruction for both classes by violating quasiconcavity on the admissible set itself. Fix \(\Omega=(0,\pi)\), \(0<\theta_*<1\), \(\gamma=\pi\theta_*\), and let \(\theta_t=\theta_*+t\cos x\). This is admissible for \(|t|<\min(\theta_*,1-\theta_*)\). Write

$$
\begin{split}
r_0&=(1-\theta_*)/c_1+\theta_*/c_2,\qquad
\rho_0=\rho_1+(\rho_2-\rho_1)\theta_*,\\
a&=(1/c_1-1/c_2)/r_0>0,\qquad b=(\rho_2-\rho_1)/\rho_0\ge0.
\end{split}
$$

Here \(b=0,\rho_0=1\) for the constant-density case. The exact second-order formula is

$$
r_0\rho_0\,\lambda(\theta_t)
=1+\frac{(5a-b)(a+b)}{12}t^2+O(t^3)
\quad (t\to0).
\tag{1}
$$

Thus the midpoint defect is strict whenever \(b<5a\). For an explicit instance with density and conductivity both varying, take \(c_1=\rho_1=1\), \(c_2=\rho_2=2\), and \(\theta_*=1/2\). Then \(a=b=2/3\), and the coefficient in (1) is \(8/27\). This supplies a counterexample with both contrasts strictly positive. In the constant-density case (1) gives the positive coefficient \(5a^2/12\) for every strictly positive conductivity contrast.

## 2. Flux transformation and actual first eigenvalue

Let \(\mathfrak a=(1-at\cos x)^{-1}\) and \(\mathfrak r=1+bt\cos x\). After multiplying by \(r_0\rho_0\), the original eigenvalue is the lowest Dirichlet eigenvalue \(\Lambda(t)\) of \(-(\mathfrak a u')'=\Lambda\,\mathfrak r u\). For a positive eigenvalue set \(v=\mathfrak a u'\), so \(u=-\mathfrak r^{-1} v'/\Lambda\). The Dirichlet boundary values of \(u\) give Neumann boundary conditions for \(v\). Differentiating the identity for \(u\) and using \(u'=\mathfrak a^{-1}v\) gives

$$
A_t v=\Lambda B_t v,\qquad
A_t v=-\bigl((1+bt\cos x)^{-1}v'\bigr)',\qquad
B_t v=(1-at\cos x)v,\qquad v'(0)=v'(\pi)=0.
\tag{2}
$$

The same formulas recover a Dirichlet eigenfunction from every positive eigenpair of (2), so the zero constant-flux mode is the only Neumann eigenvalue excluded. At \(t=0\) the eigenvalues of (2) are \(n^2\), \(n=0,1,\ldots\). The first two nonzero eigenvalues converge to \(1\) and \(4\) as \(t\to0\), since the two coefficient ratios in the generalized Neumann Rayleigh quotient uniformly tend to one and the min-max principle compares each indexed eigenvalue. Therefore a local eigenbranch near 1 computes the actual first Dirichlet eigenvalue.

On the common Neumann domain \(H_N^2(0,\pi)\), the map \(t\mapsto A_t\) is analytic into the bounded operators \(H_N^2\to L^2\) near zero, and \(B_t\) is affine. Write \(e_0=\pi^{-1/2}\) and \(e_n=(2/\pi)^{1/2}\cos nx\) for \(n\ge1\). Impose normalization \(\langle v,e_1\rangle=1\). The derivative in \((v,\Lambda)\) at \((e_1,1,0)\) of the eigenvalue equation and normalization is invertible because \(A_0-I\) is invertible from \(H_N^2\cap e_1^\perp\) onto \(L^2\cap e_1^\perp\), while the \(\Lambda\) derivative supplies \(-e_1\). The analytic implicit function theorem gives a power series for this branch and eigenfunction.

## 3. Second-order calculation

Write \(A_t=A_0+t A_1+t^2 A_2+O(t^3)\), \(B_t=I+t B_1\), \(v=e_1+t v_1+O(t^2)\) and \(\Lambda=1+t\ell_1+t^2\ell_2+O(t^3)\). With \(h=\cos x\), the coefficients are \(A_1v=b(hv')'\), \(A_2v=-b^2(h^2v')'\) and \(B_1v=-a h v\). Since

$$
(A_1-B_1)e_1=\frac a{\sqrt2}e_0+\left(\frac a2-b\right)e_2=:q,
$$

the order-one projection onto \(e_1\) gives \(\ell_1=0\) and the complementary equation is \((A_0-I)v_1=-q\). Its solution is

$$
v_1=\frac a{\sqrt2}e_0-\frac{a/2-b}{3}e_2 .
$$

Projecting the order-two equation onto \(e_1\) gives \(\ell_2=\langle A_2e_1,e_1\rangle+\langle q,v_1\rangle\), using self-adjointness of \(A_1-B_1\). Integration by parts, with \(e_1'\) zero at the boundary, gives \(\langle A_2e_1,e_1\rangle=b^2\int \cos^2x\,|e_1'|^2\,dx=b^2/4\). Thus

$$
\ell_2=\frac{b^2}{4}+\frac{a^2}{2}
-\frac{(a/2-b)^2}{3}
=\frac{(5a-b)(a+b)}{12}.
$$

## 4. Strict midpoint defect and prior scope

Reflection \(x\mapsto\pi-x\) interchanges \(\theta_t\) and \(\theta_{-t}\) and preserves their Rayleigh eigenvalues. Their midpoint is \(\theta_*\), and (1) gives \(\lambda(\theta_{\pm t})>\lambda(\theta_*)\) for every sufficiently small \(t\ne0\) when \(b<5a\). Hence the superlevel set at the endpoint value contains both endpoints and misses their midpoint. Since a pseudo-concave function is quasiconcave (v3 Definition 3 and the following paragraph), no pseudo-concave extension to any open convex neighborhood is possible for these instances.

The established arithmetic-mean pseudo-concavity theorem of the source concerns a different coefficient. The cited [Cox–Lipton two-phase conductor paper](https://www.academia.edu/17929426/Extremal_eigenvalue_problems_for_two_phase_conductors) studies the relaxed extrema, while [Casado-Díaz](https://www.numdam.org/item/AIHPC_2017__34_5_1215_0/) studies attainment by classical two-phase designs for the mass-independent minimum and uses a flux variable for that separate purpose. Those scopes do not provide the midpoint obstruction established here. The result is a family-level counterexample for each harmonic functional. The sign for \(b\ge5a\) in a given instance, and a characterization over arbitrary domains and contrasts, are separate questions.
