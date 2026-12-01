# Strong consistency of Gaussian pseudo-likelihood under stationary ergodic emissions

**Independently checked answer**

## Original problem

Fix a finite k and let (X_t)_{t>=1} be a stationary ergodic process on {1,...,k}. Conditional on the entire X-process, let (Y_t)_{t>=1} be independent, with Y_t having the univariate Gaussian density g(theta_i,.) when X_t=i, where theta_i=(mu_i,sigma_i) in R x (0,infinity); assume the true emission parameters theta_1^*,...,theta_k^* are distinct and the stationary probabilities w_i^*=P(X_t=i) are strictly positive for every i=1,...,k. From Y_1,...,Y_n, form a density estimator f_hat_n and, for each theta=(theta_1,...,theta_k), choose v^n(theta) in S_k={w in [0,infinity)^k: sum_{i=1}^k w_i=1} to minimize the L2 distance between f_hat_n and sum_{i=1}^k w_i g(theta_i,.); then maximize L_n(theta)=product_{t=1}^n sum_{i=1}^k v_i^n(theta)g(theta_i,Y_t). Does every maximum pseudo-likelihood estimator theta_hat_n converge almost surely to theta^* (up to the paper's component-label equivalence), with v^n(theta_hat_n) converging almost surely to w^*, so that the method consistently estimates both the Gaussian emission parameters and the marginal distribution of X_t despite the dependence in (Y

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 1.3, Generalization beyond the i.i.d. case; quote: "we conjecture that the consistency holds"](https://arxiv.org/abs/2510.14482)

## Result

Conditional on the whole hidden sequence, the emissions are independent, with the usual interpretation of the model that their conditional laws are the stated $g_{\theta_{X_t}}$. Let $w_{i,n}=n^{-1}\sum_{t=1}^n\mathbf1_{\{X_t=i\}}$. The stationary ergodic theorem gives $w_{i,n}\to w_i^*$ almost surely without a rate. Set $G_n=\sum_i w_{i,n}G_i$, where $G_i$ is the Gaussian CDF for label $i$. Conditional on the hidden sequence, the conditional mean of $F_n(x)$ is $G_n(x)$. At each of the $n-1$ grid quantiles $G_n^{-1}(j/n)$, Hoeffding's inequality for independent indicators gives a probability at most $2e^{-2n\eta^2}$ for a deviation $>\eta$. The quantiles are determined once the hidden sequence is fixed. Monotonicity between grid quantiles and at the two tails shows that the conditional probability of $\|F_n-G_n\|_\infty>\eta+1/n$ is at most $2n e^{-2n\eta^2}$, uniformly in the hidden sequence. At $\eta=2\sqrt{(\log n)/n}$ this is summable, so the conditional noise is of that order almost surely. Since $G_n\to F$ uniformly by the weights, $P_n\Rightarrow P$. The conditional variances of $Y_t^2$ are bounded by the maximum of finitely many Gaussian fourth moments. Kolmogorov's strong law for independent centered variables with summable variance divided by $t^2$, conditionally and then unconditionally, yields $n^{-1}\sum Y_t^2-\sum_i w_{i,n} E_i[Y^2]\to0$. This establishes the second-moment premise.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
