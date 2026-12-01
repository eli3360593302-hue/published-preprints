# Two distinct positive distances identify the parsimonious Matérn confounding model

[Research question card](../../../problems/open-systems/two-distinct-positive-distances-identify-the-parsimonious-mat-rn-confounding-model-1211b3a9-13f.md)

## Original problem

Let n be finite, let s_1,…,s_n be spatial locations with distance matrix W=(W_{ij}), and suppose Y=Zβ+U+ε, where ε∼N(0,σ_ε²I_n) and (U,Z) is jointly mean-zero Gaussian. Assume its covariance blocks are, for every 1≤i,j≤n, (Σ_UU)_{ij}=σ_U²C(φ,ν_U;W_{ij}), (Σ_ZZ)_{ij}=σ_Z²C(φ,ν_Z;W_{ij}), and (Σ_UZ)_{ij}=ρσ_Uσ_ZC(φ,(ν_U+ν_Z)/2;W_{ij}), where C(φ,ν;w)=2^(1−ν)(w/φ)^νK_ν(w/φ)/Γ(ν) for w≥0, φ>0, and ν>0; σ_U,σ_Z>0; the joint covariance of (U,Z) is positive definite; ρ≠0; and ν_U≠ν_Z. Without assuming ν_U and ν_Z known, is the full parameter vector (β,ρ,σ_U,σ_Z,φ,ν_U,ν_Z,σ_ε) identifiable from the joint distribution of (Y,Z) for this finite set of locations?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 4.3, Parsimonious Matern Covariance Models; quote: "We conjecture that even for a finite set of locations"](https://arxiv.org/abs/2602.23291)

## Result

In the finite-site model of Tang–Li–Li Eqs. (3), (11), with $\rho\ne0$, $\nu_U\ne\nu_Z$, and positive definite latent covariance, the full parameter vector is identifiable from the law of $(Y,Z)$ whenever the distance matrix contains two distinct strictly positive values. Here the common range, both smoothnesses, both marginal variances, the colocalized correlation, the treatment coefficient and the noise variance are all unknown. If there is only one positive distance, even the treatment coefficient fails to be globally identifiable. These statements concern identification from the fixed finite-dimensional distribution.

## Proof and verification

**Scope.** In the finite-site model of Tang–Li–Li Eqs. (3), (11), with \(\rho\ne0\), \(\nu_U\ne\nu_Z\), and positive definite latent covariance, the full parameter vector is identifiable from the law of \((Y,Z)\) whenever the distance matrix contains two distinct strictly positive values. Here the common range, both smoothnesses, both marginal variances, the colocalized correlation, the treatment coefficient and the noise variance are all unknown. If there is only one positive distance, even the treatment coefficient fails to be globally identifiable. These statements concern identification from the fixed finite-dimensional distribution.

**Original question.** Tang, Li and Li, [*Identifiability of Treatment Effects with Unobserved Spatially Varying Confounders*, arXiv:2602.23291v1, §4.3, after Theorem 6](https://arxiv.org/html/2602.23291v1#S4.SS3), conjecture finite-site identifiability under the parsimonious model in their Eq. (11). The sharp design condition is two positive distances, as well as the diagonal observations which are intrinsic to the distribution. The generic distinct-site design with at least three sites meets this condition.

## 1. Counting zeros of differences

Use the source convention for \(C(\phi,\nu;w)\). The modified Bessel integral, for example [DLMF 10.32.10](https://dlmf.nist.gov/10.32.E10), gives

$$
C(\phi,\nu;w)=
\frac{1}{\Gamma(\nu)}\int_0^\infty t^{\nu-1}e^{-t}
   e^{-w^2/(4\phi^2t)}\,dt
=\int_0^\infty e^{-w^2s}h_{a,\nu}(s)\,ds,
\quad
h_{a,\nu}(s)=\frac{a^\nu}{\Gamma(\nu)}s^{-\nu-1}e^{-a/s},
\quad a=\frac{1}{4\phi^2}.
\tag{1}
$$

This formula also gives the normalization \(C(\phi,\nu;0)=1\).

We use the following elementary property of the Laplace transform. A continuous integrable real \(h\), not identically zero and with at most \(r\) changes of sign on \((0,\infty)\), cannot have zero transforms at \(r+1\) distinct nonnegative sample values \(t_0,\ldots,t_r\). To prove it, take \(r\) to be the actual number of crossing points. A nonzero linear combination of the \(r+1\) exponentials \(e^{-t_i s}\) can be made to vanish at those \(r\) points by solving a homogeneous system. A real exponential sum with \(m\) distinct exponents and nonzero coefficients has at most \(m-1\) zeros counted with multiplicity. This follows by dividing by one exponential, differentiating, and inducting using Rolle's theorem. Consequently the chosen combination has exactly the crossing points as simple zeros, with no additional zeros. Change its overall sign to match \(h\) on its nonzero intervals. The integral of their product is then strictly positive, whereas the hypothesized transforms make it zero. In the applications below the mixing densities and their differences are analytic on \((0,\infty)\), with finitely many zeros unless identically zero, so crossing points require no limiting convention.

Two consequences suffice. First, for any two parameter pairs \((a,\nu)\ne(\tilde a,\tilde\nu)\), the difference \(h_{a,\nu}-h_{\tilde a,\tilde\nu}\) has at most two sign changes. The logarithmic ratio of these positive densities is

$$
\text{constant}+(\tilde\nu-\nu)\log s+\frac{\tilde a-a}{s}.
\tag{2}
$$

Its derivative is an affine function of \(s\) divided by \(s^2\), with at most one zero, and the ratio is nonconstant. Thus the Laplace transforms in (1) cannot agree simultaneously at three distinct squared distances. Second, for fixed \(a\) and at most three distinct shape parameters, a nonzero linear combination of the associated densities has at most two zeros. Divide the combination by \(e^{-a/s}s^{-1}>0\) and put \(u=\log s\). The remaining combination is a sum of at most three distinct real exponentials in \(u\). Thus for any three distinct squared distances, the Matérn functions with fixed \(\phi\) and up to three distinct smoothnesses are linearly independent on those distances.

## 2. Recover all parameters from the original joint law

Let \(w_1<w_2\) be two positive distances that occur in the design. The law gives \(\sigma_Z^2=\operatorname{var}(Z_i)\), and gives the normalized Matérn covariance of \(Z\) at \(0,w_1,w_2\). The first consequence of (1)–(2) identifies \(\phi,\nu_Z\).

Let \(\nu_C=(\nu_U+\nu_Z)/2\) and \(\gamma=\rho\sigma_U\sigma_Z\). The cross block of the observed distribution has entries

$$
B(w)=\beta\sigma_Z^2 C(\phi,\nu_Z;w)
+\gamma C(\phi,\nu_C;w).
\tag{3}
$$

Compare two putative representations in (3) on the same \(0,w_1,w_2\), with \(\phi,\nu_Z,\sigma_Z^2\) already identified. Their difference is a combination of at most three Matérn functions of fixed range. If their \(\nu_C\)'s differed, each distinct \(\nu_C\) would have a nonzero coefficient, since \(\rho\ne0\) and \(\nu_U\ne\nu_Z\). This contradicts the second consequence of (1). The common \(\nu_C\) and the two coefficients are therefore unique. This gives \(\nu_U,\beta,\gamma\).

The remaining observed block is

$$
\operatorname{cov}(Y_i,Y_j)=
\beta^2\sigma_Z^2 C(\phi,\nu_Z;w)
+2\beta\gamma C(\phi,\nu_C;w)
+\sigma_U^2 C(\phi,\nu_U;w)
+\sigma_\epsilon^2\,\mathbf 1_{i=j},
\quad w=W_{ij}.
\tag{4}
$$

At either positive distance \(C(\phi,\nu_U;w)>0\) by (1), so an off-diagonal entry yields \(\sigma_U^2\). A diagonal entry yields \(\sigma_\epsilon^2\), and \(\rho=\gamma/(\sigma_U\sigma_Z)\). This proves global identification on the stated finite design.

## 3. Sharp failure with only one positive distance

Fix a distinct-site design whose only positive distance is \(w>0\), for instance two sites. Start with any strictly admissible parameter vector with positive noise variance and nonzero sufficiently small \(\rho\), and with \(\nu_U\ne\nu_Z\). The usual whole-field condition can also be imposed strictly. In the parsimonious bivariate Matérn model of [Gneiting–Kleiber–Schlather, Theorem 1 with two components](https://amath.colorado.edu/faculty/kleiberw/papers/Gneiting2010.pdf), it admits an open interval about zero in the colocalized correlation, whose positive endpoints in absolute value depend continuously on the smoothnesses.

Write \(Z_w=C(\phi,\nu_Z;w)\) and hold \(\phi,\nu_Z,\sigma_Z\) fixed. Vary the candidate smoothness \(\nu'_U\) slightly and set \(\nu'_C=(\nu'_U+\nu_Z)/2\), \(C'_w=C(\phi,\nu'_C;w)\). The covariance at a fixed positive distance is strictly increasing with smoothness for fixed range. In (1) use the first integral, with a gamma random variable of shape \(\nu\) and rate one. Increasing its shape amounts in law to adding an independent strictly positive gamma variable, and the integrand \(e^{-w^2/(4\phi^2t)}\) is strictly increasing in \(t>0\). Thus \(C'_w\ne Z_w\) near the starting parameter, and \(C'_w\) changes strictly as \(\nu'_U\) varies.

For the two observed cross-covariance values \(B(0),B(w)\), define

$$
\gamma'=\frac{B(w)-Z_w B(0)}{C'_w-Z_w},
\qquad
\beta'=\frac{B(0)-\gamma'}{\sigma_Z^2}.
\tag{5}
$$

The numerator in \(\gamma'\) is nonzero at the starting parameter. Therefore \(\beta'\ne\beta\) for a different sufficiently close \(\nu'_U\). The two cross-covariance values and all observed \(Z\) covariances stay the same. From (4) at \(w\), solve for \(\sigma_U'^2\) with the fixed observed outcome covariance at \(w\) and the new \(\beta',\gamma',\nu'_C,\nu'_U\). Its denominator is \(C(\phi,\nu'_U;w)>0\). Use (4) on the diagonal to solve for \(\sigma_\epsilon'^2\) and put \(\rho'=\gamma'/(\sigma'_U\sigma_Z)\). All these operations vary continuously through the starting vector. Strict positive definiteness, positive noise variance, nonzero cross correlation and distinct smoothness remain valid for sufficiently small perturbations. If a whole-field process is required, strictness of the open spectral admissibility bound just cited is also preserved. Every entry of the observable covariance remains unchanged while the treatment coefficient changes, so the centered Gaussian laws are identical. With a single site one can vary \(\beta\) and adjust \(\gamma\) and the diagonal outcome variance in the same way directly, without any distance information.

## Source comparison

The original Theorem 6 assumes distances whose maximum tends to infinity with the sample size. The source's finite-site Appendix A7 fixes the distinct smoothnesses in advance. Its general Theorem 5 asks for three-function independence on the off-diagonal distances, while the argument here first identifies the common unknown range from the marginal block using the diagonal plus two positive distances and then proves exactly the independence needed at that same range. The Laplace density in (1) and the signed zero-count argument give the missing finite-site return. Related fixed-domain asymptotic identifiability results concern equivalence of Gaussian measures, a different observation criterion from equality of the finite joint laws used here. Searches by exact source, authors and finite Matérn unknown-smoothness criterion located no prior same-contract finite-site threshold.
