# Two distinct positive distances identify the parsimonious Matérn confounding model

[Read the full proof](../../proof-notes/2026-12-01/open-systems/two-distinct-positive-distances-identify-the-parsimonious-mat-rn-confounding-model-1211b3a9-13f.md)

**Independently checked answer**

## Original problem

Let n be finite, let s_1,…,s_n be spatial locations with distance matrix W=(W_{ij}), and suppose Y=Zβ+U+ε, where ε∼N(0,σ_ε²I_n) and (U,Z) is jointly mean-zero Gaussian. Assume its covariance blocks are, for every 1≤i,j≤n, (Σ_UU)_{ij}=σ_U²C(φ,ν_U;W_{ij}), (Σ_ZZ)_{ij}=σ_Z²C(φ,ν_Z;W_{ij}), and (Σ_UZ)_{ij}=ρσ_Uσ_ZC(φ,(ν_U+ν_Z)/2;W_{ij}), where C(φ,ν;w)=2^(1−ν)(w/φ)^νK_ν(w/φ)/Γ(ν) for w≥0, φ>0, and ν>0; σ_U,σ_Z>0; the joint covariance of (U,Z) is positive definite; ρ≠0; and ν_U≠ν_Z. Without assuming ν_U and ν_Z known, is the full parameter vector (β,ρ,σ_U,σ_Z,φ,ν_U,ν_Z,σ_ε) identifiable from the joint distribution of (Y,Z) for this finite set of locations?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 4.3, Parsimonious Matern Covariance Models; quote: "We conjecture that even for a finite set of locations"](https://arxiv.org/abs/2602.23291)

## Result

In the finite-site model of Tang–Li–Li Eqs. (3), (11), with $\rho\ne0$, $\nu_U\ne\nu_Z$, and positive definite latent covariance, the full parameter vector is identifiable from the law of $(Y,Z)$ whenever the distance matrix contains two distinct strictly positive values. Here the common range, both smoothnesses, both marginal variances, the colocalized correlation, the treatment coefficient and the noise variance are all unknown. If there is only one positive distance, even the treatment coefficient fails to be globally identifiable. These statements concern identification from the fixed finite-dimensional distribution.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
