# Exact Gaussian mixture NPMLE also misses the parametric chi-square rate at an infinite-support truth

[Read the full proof](../../proof-notes/2026-12-01/open-systems/exact-gaussian-mixture-npmle-also-misses-the-parametric-chi-square-rate-at-an-infinite-s-14604b17-da0.md)

**Independently checked answer**

## Original problem

Fix integers d >= 1 and b in {0,...,d}, a bounded parameter set Theta subseteq R^b x (0,infinity)^(d-b), and the product Gaussian/Poisson mixture model p_theta(x)=product_{l=1}^d p_{theta_l}(x_l), where p_{theta_l}(x_l)=(2pi)^(-1/2)exp(-(x_l-theta_l)^2/2) for 1 <= l <= b and p_{theta_l}(x_l)=theta_l^{x_l}exp(-theta_l)/x_l! for b+1 <= l <= d, with the corresponding product Lebesgue/counting base measure. For every probability measure g_0 supported on Theta that is not discrete with finitely many support points, if X_1,...,X_n are i.i.d. from f_{g_0}(x)=integral_Theta p_theta(x) dg_0(theta) and hat g is an exact maximizer over all probability measures g supported on Theta of ell_n(f_g)=sum_{i=1}^n log f_g(X_i), does the exact NPMLE satisfy n chi^2(f_{hat g},f_{g_0})=O_P(1), where chi^2(f,f_{g_0})=integral (f/f_{g_0}-1)^2 f_{g_0} dmu?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Remark 2.3 (Nonparametric behavior when g0 is not finitely discrete); quote: "However, this statement does not preclude the possibility that the NPMLE itself may still achieve a parametric rate."](https://arxiv.org/abs/2604.12087)

## Result

Let $B_n(x)=\sqrt n(\mathbb P_n((-\infty,x])-P_0((-\infty,x]))$ and $F_0$ be the true cdf. Integration by parts applies pathwise to differences of these bounded $C^1$ scores, with boundary terms zero. Moreover

$$
\mathbb E|B_n(x)|\le\sqrt{F_0(x)(1-F_0(x))},
$$

whose integral over $\mathbb R$ is finite by Gaussian tails and the bounded shift. Hence on a fixed compact interval the product of the uniform derivative difference and the tight random variable $\int |B_n|$ tends to zero in probability. Outside large compact intervals the uniform derivative bound times the integral of $|B_n|$ has uniformly small expectation. This proves

$$
\sqrt n(\mathbb P_n-P_0)\big[s_a(\hat g,\cdot)-s_a(g_0,\cdot)\big]=o_{\mathbb P}(1). \tag{2}
$$

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
