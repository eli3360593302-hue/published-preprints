# A strict Bayesian constant gap for non-adaptive one-bit Gaussian measurements

**Independently checked answer**

## Original problem

Let X_1,...,X_n be independent N(θ,σ²) observations, where θ is drawn once from an absolutely continuous prior on a closed set Θ⊆R. In the fully distributed one-bit model, for every i=1,...,n an encoder transmits a measurable bit M_i∈{-1,1} that is a function only of X_i, and an estimator θ-hat_n is a function only of M_1,...,M_n. Since every such scheme is also an adaptive one-bit scheme, its Bayes MSE E[(θ-hat_n-θ)²] is asymptotically bounded below by σ²π/(2n). Does there exist a fully distributed one-bit encoding and estimation scheme with lim_{n→∞} n E[(θ-hat_n-θ)²]=σ²π/2 (equivalently, asymptotic relative efficiency π/2 relative to the full-sample empirical-mean benchmark σ²/n); if not, what is the infimum asymptotic relative efficiency over fully distributed one-bit schemes?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[I. Introduction; quote: "Clearly, the minimal penalty on the efficiency of π/2 also holds under setting (iii), although the question whether this efficiency is achievable (or otherwise, what is the minimal ARE) remains open."](https://arxiv.org/abs/1708.00952)

## Result

A strict Bayesian constant gap for non-adaptive one-bit Gaussian measurements.

The $\pi/2$ penalty is strictly unattainable for each original non-atomic prior satisfying the source's van Trees hypotheses, even for arbitrary measurable detectors changing with $n$ and with known ex ante randomization. There is an exact, attained design-measure variational formula for the infimum asymptotic constant if the prior is compactly supported. The variational expression is a lower bound also for the full unbounded-support setting. Attainability of that exact expression under general unbounded supports remains outside this result.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
