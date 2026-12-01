# The index-plot fraction under diverging contamination, and efficiency of the LTS refit

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-index-plot-fraction-under-diverging-contamination-and-efficiency-of-the-lts-refit-437ce8c4-0cf.md)

**Independently checked answer**

## Original problem

For every asymptotic sequence y_i=mu_circ+sigma_circ epsilon_i (i=1,...,n), with mu_circ in R, sigma_circ>0, a deterministic set zeta_n of h good-observation indices, h->infinity, h/n->lambda for 1/2<lambda<=1, i.i.d. normal errors epsilon_i for i in zeta_n, and otherwise unspecified outlier errors satisfying 1/(min_{j in zeta_n^c} epsilon_j^2)->p 0, let lambda_hat_IP be the estimate of lambda produced by the standard index-plot method and set h_hat/n=lambda_hat_IP. Is lambda_hat_IP inconsistent for lambda, and does the LTS location estimator obtained by minimizing the within-subset residual sum of squares over all h_hat-subsets fail to have the oracle property of the infeasible average over zeta_n—equivalently, fail to attain its fully efficient asymptotically standard-normal inference under this LTS model?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 4.1, Benchmark: Least Trimmed Squares; quote: "A detailed analysis is likely to show that this method is not consistent and therefore will not result in a fully efficient LTS estimator."](https://arxiv.org/abs/2502.09145)

## Result

The index-plot fraction under diverging contamination, and efficiency of the LTS refit.

The $h=h_n$ observations at the given deterministic good indices have independent $N(\mu,\sigma^2)$ errors about $\mu$, $h/n\to\lambda\in(1/2,1]$, and the minimum absolute size (in units of $\sigma$ around $\mu$) of the other observations tends to infinity in probability. No independence or mutual spread assumption is imposed on those other observations. The preliminary location is the exact LTS with $k_n/n\to 1/2$ and its usual raw RMS $\hat s$, or the same with an asymptotically identical denominator. Write $b>0$ for the fixed coefficient in the rule $|Y_i-\widehat\mu_{\rm pilot}|\le b\hat s$; equivalently $b=2.5$ times the chosen normal scale correction, when the scaled residuals are compared to $2.5$. No numerical convention for that correction is needed for the conclusions. Denote the resulting count by $\widehat h$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
