# Exact parameter-set criterion for uniform Hellinger and chi-square comparability in Poisson mixtures

**Supplementary result**

## Original problem

Fix an integer d >= 1 and a bounded parameter set Theta subset (0,infinity)^d. For each theta=(theta_1,...,theta_d) in Theta, let p_theta be the product Poisson density on N^d, p_theta(x)=product_{l=1}^d theta_l^{x_l} exp(-theta_l)/x_l!, and, for every probability measure g supported on Theta, let f_g(x)=integral_Theta p_theta(x) dg(theta). Does there exist a finite constant C_Theta such that, for every pair of mixing distributions g,g_0 supported on Theta, chi^2(f_g,f_{g_0}) <= C_Theta H^2(f_g,f_{g_0}), where chi^2(f,f_0)=||f/f_0-1||_{L_2(f_0 dmu)}^2 and H^2(f,f_0)=||sqrt(f/f_0)-1||_{L_2(f_0 dmu)}^2, with mu the counting measure on N^d? (The reverse domination H^2(f,f_0) <= chi^2(f,f_0) holds in general.)

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Remark 2.1 (Adaptation of the NPMLE to finitely discrete g0); quote: "While the chi-square divergence dominates the Hellinger distance in general, it was recently shown that, for Gaussian location mixtures with bounded mixing support, the two divergences are in fact equivalent; see Theorem 21 in Jia et al. (2023). We are not aware of an analogous equivalence result for Poisson mixtures."](https://arxiv.org/abs/2604.12087)

## Result

**Theorem.** Write $a_j=\inf_{\theta\in\Theta}\theta_j$, $b_j=\sup_{\theta\in\Theta}\theta_j<\infty$. There is a finite $C_\Theta$ such that $H^2(p,q)\le\chi^2(p,q)\le C_\Theta H^2(p,q)$ for all $g,g_0$ supported on $\Theta$ if and only if $\min_j a_j>0$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
