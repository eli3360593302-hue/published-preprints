# The DCA p4 sublinear bounds are not sharp even at two steps

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-dca-p4-sublinear-bounds-are-not-sharp-even-at-two-steps-c08ad291-dd8.md)

**Independently checked answer**

## Original problem

Let d>=1, let F=f_1-f_2 be lower bounded on R^d, and let f_i belong to F_{mu_i,L_i} for i=1,2, where L_i in (0,infinity], mu_i<L_i, and F_{mu,L} consists of proper lower-semicontinuous functions f such that f-(mu/2)||.||^2 and (L/2)||.||^2-f are convex (with only the first condition when L=infinity). Assume at least one of f_1,f_2 is smooth, mu_1+mu_2>0 or mu_1=mu_2=0, and that N>=1 DCA iterations are well defined: choose g_2^k in partial f_2(x^k) and x^{k+1} in argmin_w{f_1(w)-<g_2^k,w>}, so that some g_1^{k+1} in partial f_1(x^{k+1}) equals g_2^k. For every admissible parameter quadruple in one of the following domains: p_1: L_1>=L_2>mu_1>=0 and [mu_2>=0, or mu_1>-mu_2>0 with mu_1^{-1}+mu_2^{-1}+L_2^{-1}<=L_1^{-1}(2+L_2/mu_2)]; p_2: L_2>=L_1>mu_2>=0 and [mu_1>=0, or mu_2>-mu_1>0 with mu_1^{-1}+mu_2^{-1}+L_1^{-1}<=L_2^{-1}(2+L_1/mu_1)]; p_3: mu_1>-mu_2>0, L_2>mu_1, L_1>mu_2, and L_1^{-1}(2+L_2/mu_2)<=mu_1^{-1}+mu_2^{-1}+L_2^{-1}<=0; or p_4: mu_2>-mu_1>0, L_2>mu_1, L_1>mu_2, and L_2^{-1}(2+L_1/mu_1)<=mu_1^{-1}+mu_2^{-1}+L_1^{-1}<=0, are the corresponding constants p_i=sigma_i+sigma_i^+ sharp for every N in the DCA rate (1/2)min_{0<=k<=N}||g_1^k-g_2^k||^2 <= [F(x^0)-F(x^N)]/[p_i N] (and, when L_1>mu_2, in the strengthened denominator p_i N+1/(L_1-mu_2) with F(x^N) replaced by F^*=inf F)? Here for p_1, sigma_1=L_2^{-1}(L_2-mu_1)/(L_1-mu_1) and sigma_1^+=L_2^{-1}[1+(L_2^{-1}-L_1^{-1})/(mu_1^{-1}-L_1^{-1})]; for p_2, sigma_2=L_1^{-1}[1+(L_1^{-1}-L_2^{-1})/(mu_2^{-1}-L_2^{-1})] and sigma_2^+=L_1^{-1}(L_1-mu_2)/(L_2-mu_2); for p_3, sigma_3=L_1^{-1}(mu_1^{-1}+mu_2^{-1}+L_2^{-1})/(mu_1^{-1}+mu_2^{-1}+L_2^{-1}-L_1^{-1}) and sigma_3^+=1/(L_2+mu_2); and for p_4, sigma_4=1/(L_1+mu_1) and sigma_4^+=L_2^{-1}(mu_1^{-1}+mu_2^{-1}+L_1^{-1})/(mu_1^{-1}+mu_2^{-1}+L_1^{-1}-L_2^{-1}).

[Section III](https://arxiv.org/abs/2403.16864)

## Result

**Original.** , Rotaru–Patrinos–Glineur arXiv:2403.16864v1 Conjecture III.2, Theorem III.2 Eqs. (2),(3), Table I and literal DCA argmin in §II. For regimes $p_1,\ldots,p_4$ the source conjectures tightness at every horizon. This is false for $p_4$ with two steps, both for the trajectory-decrease form and for the strengthened initial-optimal-gap form. We give strict universal improvements at a fixed admissible parameter tuple, with all source assumptions and nonzero admissible examples.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
