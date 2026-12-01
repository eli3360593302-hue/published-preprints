# The dimension-four cutoff for the truncated multiscale Poisson test

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-dimension-four-cutoff-for-the-truncated-multiscale-poisson-test-0baf85f1-4bb.md)

**Independently checked answer**

## Original problem

For each integer q≥1, let N_a, N_b be independent Poisson point processes on a compact X⊂R^q with intensities λ_a, λ_b w.r.t. ν; λ=λ_a+λ_b, n=∫_X λ dν, 0<c_min=inf λ ≤ sup λ = c_max<∞. Let δ=(λ_a−λ_b)/λ be Lipschitz (|δ(x)−δ(y)| ≤ C_H‖x−y‖_2), no smoothness assumed for λ_a, λ_b separately. Consider the level-α global two-sample test of H_0: λ_a=λ_b built from randomized conditional binomial p-values on a dyadic partition with R=⌊log_2(n/2)−log_2(c_max/c_min)⌋ levels, equal-ν-volume cells I_l^{(r)} with diam ≤ C_d 2^{−r/q}, Fisher combination within each level and the multiscale combination over levels. Remark 6 conjecture: is this test minimax-rate optimal (up to logs) for alternatives in this Lipschitz class measured by ∫δ^2 λ/n dν for every q≤4, and minimax-rate suboptimal for every q>4? (q=1 benchmark: separation n^{−4/5} matches the known lower bound.)

Separation measured in the weighted L^2 norm of δ; minimax rates up to logarithmic factors; the specific test as constructed in the source.

[Section 4, Remark 6; quote: "We conjecture that when (λa−λb)/λ is Lipschitz, our test is minimax optimal when q ≤ 4 and suboptimal when q > 4."](https://arxiv.org/abs/2406.03681)

## Result

**Result and scope.** Write $n=\int\lambda\,d\nu$, $\lambda=\lambda_a+\lambda_b$, $\delta=(\lambda_a-\lambda_b)/\lambda$, and $\rho=\int\delta^2\lambda\,d\nu/n$. Fix the positive Lipschitz bound, pooled-intensity comparability bound $\kappa$, and $\alpha,\beta\in(0,1)$ with $\alpha+\beta<1$. Keep the paper's fixed partitions, equal reference masses, diameter bound, randomized exact binomial p-values, and finest level $R$. For all $q$, the validly calibrated original Fisher aggregation attains the squared separation rate $n^{-\min\{4/(q+4),\,2/q\}}$ up to logs. On the unit cube, for every fixed permissible hierarchy, the matching Fisher lower comparison and the full-data exponent $4/(q+4)$ prove the conjecture in the dimension-$q$ minimax problem. On any fixed compact positive-volume Lebesgue design, the same comparison holds up to logs, with constants depending on the support; see section 4. For genuinely lower-dimensional reference measures an ambient $q$-dimensional strict suboptimality assertion would fail in general, as a one-dimensional interval retains exactly the one-dimensional benchmark under an isometric embedding. Section 5 distinguishes the source's separately stated Bonferroni calibration, exact resampling, and finite raw resampling.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
