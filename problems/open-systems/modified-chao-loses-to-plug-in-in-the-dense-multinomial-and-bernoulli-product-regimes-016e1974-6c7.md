# Modified Chao loses to plug-in in the dense multinomial and Bernoulli-product regimes

**Correction to a public claim**

## Original problem

Let k\ge 1 and let \Delta_k be the class of discrete distributions P for which every atom x with p_x>0 satisfies p_x\ge 1/k. For a sample, let \varphi_i be the number of positive-probability symbols observed exactly i times, let \varphi_0 be the number observed zero times, and use the modified Chao unseen-species estimator \hat U^{\mathrm{mc}}=\varphi_1^2/[2(\varphi_2+1)]. In place of the Poisson sampling model with N\sim\mathrm{Poi}(n), under which the paper proves \max_{P\in\Delta_k}\mathbb E_P[(\hat U^{\mathrm{mc}}-\varphi_0)^2]\le k^2(1+n/(k\alpha))^{-4}e^{-2n/k}+\epsilon(n,k), where \alpha=0.5569\ldots solves u^2=4e^{-2}e^{-u} and \epsilon(n,k)=4k^4/(n^{4/5}-\sqrt{4/\pi})^3+32.28k^4/n^{12/5}+98.97k^3/n^{11/5}+2k^2/n^{6/5}+1.77k/n^{1/5}+22.21k^2/n^2, can one prove corresponding worst-case MSE bounds for \hat U^{\mathrm{mc}} under each of the multinomial and Bernoulli-product sampling models, and thereby recover, for n=\Omega(k), the same improvement over the plug-in estimator (in particular, a factor (k/n)^4 when n\ge k)?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 1.1, Preliminaries and Notation; quote: "Support size estimation has been studied in a number of different statistical models, including multinomial \[GT56\], Poisson, and Bernoulli-product models \[Col+12\]. Following \[Cha84; OSW16\], we study t…](https://arxiv.org/abs/2001.04130)

## Result

The same calculation for independent $\mathrm{Poi}(\lambda_n)$ occupancies proves divergence in the original Poisson model. There the probability of a designated singleton is $\lambda_ne^{-\lambda_n}$, the other occupancies are unaffected by conditioning, and their probability to be at most two is $e^{-\lambda_n}(1+\lambda_n+\lambda_n^2/2)$. The exact equal-mass worst plug-in risk follows by the same pointwise upper bounds, and also agrees with the paper’s Lemma 1 calculation. The result therefore refutes the post-Theorem-2 no-remainder comparison even in the source model, while leaving the upper bound of Theorem 2, which includes a polynomial additive term, compatible with the lower bound. It does not decide a comparison restricted to regimes in which that additive term is negligible.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
