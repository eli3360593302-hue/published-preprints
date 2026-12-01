# Exact finite-parameter Fisher singularity of the extended skew-normal family

[Research question card](../../../problems/graphs-and-geometry/exact-finite-parameter-fisher-singularity-of-the-extended-skew-normal-family-f825eecc-c2b.md)

## Original problem

Let Y have the bivariate extended skew-normal density f(y;θ)=φ₂(y−ξ;Ω)Φ(τ√(1+αᵀRα)+αᵀD⁻¹(y−ξ))/Φ(τ), y∈ℝ², where φ₂(·;Ω) is the centered bivariate normal density with covariance Ω, Φ is the standard normal distribution function, ξ∈ℝ², Ω is any positive-definite 2-by-2 matrix, D=diag(√Ω₁₁,√Ω₂₂), R=D⁻¹ΩD⁻¹, α=(α₁,α₂)ᵀ∈ℝ², and τ∈ℝ. For the full direct parameter vector θ=(ξ₁,ξ₂,Ω₁₁,Ω₁₂,Ω₂₂,α₁,α₂,τ), let I(θ) be the expected Fisher information matrix for one observation. Numerical exploration suggests singularity at α=(0,0) and also shows determinants approaching zero when some parameters diverge. Is I(θ) singular at finite parameter values if and only if α=(0,0)?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 3.5.2, Numerical exploration; quote: "It appears that the matrix is singular only when $\alpha=(0,0)$, but not with other values of the asymmetry parameter."](https://arxiv.org/abs/2309.10502)

## Result

For every finite direct parameter in the bivariate extended skew-normal family, with arbitrary positive definite $\Omega$, expected Fisher information is singular exactly at $\alpha=0$. In fact the same argument applies to arbitrary finite dimension $d$, where the rank on $\alpha=0$ is $d+d(d+1)/2$.

## Proof and verification

**Scope.** For every finite direct parameter in the bivariate extended skew-normal family, with arbitrary positive definite \(\Omega\), expected Fisher information is singular exactly at \(\alpha=0\). In fact the same argument applies to arbitrary finite dimension \(d\), where the rank on \(\alpha=0\) is \(d+d(d+1)/2\).

## Source and decisive test

[Franco–Azzalini, METRON 83 (2025), 235–259, §3.5.2 discussion at Figures 4–5](https://link.springer.com/article/10.1007/s40300-024-00278-3), and [arXiv:2309.10502v1, §3.5.2, Numerical exploration](https://arxiv.org/html/2309.10502v1#S3.SS5.SSS2). The source conjectures from numerical evaluation that the expected information is singular only at zero slant. The original two-dimensional chart varies all eight parameters; in particular the extension parameter \(\tau\) remains free even when evaluated at \(\tau=0\). The first test is whether score linear dependence can hold on rays where the skewing probability tends to one.

## Smooth chart and score representation

Let \(D=\operatorname{diag}(\sqrt{\Omega_{11}},\dots,\sqrt{\Omega_{dd}})\), \(R=D^{-1}\Omega D^{-1}\), and set
\[
 b=D^{-1}\alpha,\qquad a=\tau\sqrt{1+b^{\mathsf T}\Omega b}-b^{\mathsf T}\xi.
\]
The change from \((\xi,\Omega,\alpha,\tau)\) to \((\xi,\Omega,b,a)\) is a smooth diffeomorphism on the whole parameter domain, with inverse \(\alpha=Db\) and \(\tau=(a+b^{\mathsf T}\xi)/\sqrt{1+b^{\mathsf T}\Omega b}\). The density becomes
\[
 f(y)=\phi_d(y-\xi;\Omega)\,\frac{\Phi(a+b^{\mathsf T}y)}{\Phi(\tau)}.
\]
Under an arbitrary directional derivative \((u,H,v,w)\) in the latter coordinates (\(H\) symmetric), the score is
\[
\begin{aligned}
 S(y)&=Q(y)+\lambda(a+b^{\mathsf T}y)(w+v^{\mathsf T}y),\\
 Q(y)&=-\tfrac12\operatorname{tr}(\Omega^{-1}H)+u^{\mathsf T}\Omega^{-1}(y-\xi)
      +\tfrac12(y-\xi)^{\mathsf T}\Omega^{-1}H\Omega^{-1}(y-\xi)
      -\lambda(\tau)\dot\tau,
 \qquad \lambda=\phi/\Phi.
\end{aligned}
\]
Here \(\dot\tau\) is constant in \(y\).

The directional scores are square-integrable. Indeed \(\lambda(s)\) is bounded for \(s\ge0\), and for \(s=-z\le0\) the Gaussian integral over \([z,z+1/(z+1)]\) gives \(\Phi(-z)\ge e^{-3/2}\phi(z)/(z+1)\). Thus \(\lambda(s)=O(1+|s|)\). The density is bounded above by the Gaussian density times \(1/\Phi(\tau)\). In a small compact parameter neighborhood, the first and second derivatives of \(f\) are bounded by a polynomial times a fixed Gaussian envelope by differentiating the displayed product. The covariance matrices stay uniformly positive definite and bounded above, and \(\Phi(\tau)\) stays positive. Therefore the standard identity between the negative expected Hessian and the score Gram matrix holds by differentiation under the normalization integral. Smooth coordinate changes preserve the rank of this Gram matrix.

## Nonsingularity for nonzero slant

Suppose \(b\ne0\) and the information annihilates some tangent. Its squared directional score has mean zero, so \(S(y)=0\) almost surely. Since the density is strictly positive on \(\mathbb R^d\) and \(S\) is continuous, this equality holds for all \(y\).

For arbitrary \(y_0\), take \(y=y_0+tb\), with \(t\to+\infty\). The affine argument of \(\lambda\) tends to \(+\infty\) at positive linear speed, so \(\lambda(a+b^{\mathsf T}(y_0+tb))=O(e^{-c t^2})\) for some \(c>0\) along that ray. Hence \(Q(y_0+tb)\to0\), since \(w+v^{\mathsf T}(y_0+tb)=O(1+t)\). A real polynomial in \(t\) tending to zero at \(+\infty\) is identically zero. In particular \(Q(y_0)=0\) and \(Q\) vanishes identically because \(y_0\) was arbitrary.

The remaining score identity, together with \(\lambda>0\), gives \(v=w=0\). The quadratic part of \(Q\) gives \(\Omega^{-1}H\Omega^{-1}=0\), hence \(H=0\). Its linear part gives \(u=0\). The tangent is trivial, and the information is positive definite.

## Slant zero

At \(b=0\), \(\tau=a\), and the density is the Gaussian for every \(a\); varying only \(a\) is a nonzero null direction. More precisely \(\dot\tau=w+v^{\mathsf T}\xi\) at \(b=0\), so
\[
 S(y)=-\tfrac12\operatorname{tr}(\Omega^{-1}H)
       +\tfrac12(y-\xi)^{\mathsf T}\Omega^{-1}H\Omega^{-1}(y-\xi)
       +(u^{\mathsf T}\Omega^{-1}+\lambda(a)v^{\mathsf T})(y-\xi).
\]
It vanishes exactly when \(H=0\) and \(u=-\lambda(a)\Omega v\), with \(w,v\) free. This gives the rank stated above. In particular the bivariate direct \(8\times8\) matrix has rank \(5\) there.

## Closest earlier results

The VoR gives the bivariate expected information entries, pays singularity at zero slant and reports the converse as a numerical observation in §3.5.2. [Canale (2011), §§3–4](https://iris.unito.it/retrieve/e27ce426-e6ca-2581-e053-d805fe0acbaa/metron2011.pdf) and Azzalini–Capitanio's monograph §3.1 discuss the scalar extended model. Their §5.3 gives the multivariate density and the vanishing of the extension parameter at zero slant. [Hallin–Ley, Bernoulli 18 (2012), §§2–3](https://doi.org/10.3150/12-BEJ346) concern singularity at the symmetry point in skew-symmetric families. The unrestricted original bivariate chart contains an independently varying extension parameter, including skewings which are not pointwise complements under reflection. The original journal, source arXiv, [Azzalini's bibliography](https://www.azzalini.it/SN/abstracts.html) and indexed searches in MathDB, clawrXiv, Hexagon, GitHub and Lean were checked without identifying a proof covering all finite bivariate direct parameters. Independent review is pending.
