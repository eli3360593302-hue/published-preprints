# Exact asymptotic gradient-residual rate in the actual p6 DCA

**Independently checked answer**

## Original problem

Let F=f_1-f_2 be lower bounded on R^d, where, for i=1,2, f_i belongs to F_{mu_i,L_i}:={f proper and lower semicontinuous : f-(mu_i/2)||.||^2 and (L_i/2)||.||^2-f are convex}, with L_i in (0,infinity], mu_i in R, and mu_i<L_i; assume at least one of f_1,f_2 is smooth and mu_1+mu_2>0 or mu_1=mu_2=0. For a well-defined DCA trajectory x^0,...,x^N, at each k select g_2^k in partial f_2(x^k) and x^{k+1} in argmin_w {f_1(w)-<g_2^k,w>}, and take g_1^k in partial f_1(x^k). Establish the conjectured asymptotically exact sublinear residual bound, for all sufficiently large integers N, in either of the following respective regimes (also assuming L_1>mu_2 and L_2>mu_1): p5, mu_1>-mu_2>0, L_1>mu_2, and max{L_1^{-1}(2+L_2/mu_2),0}<mu_1^{-1}+mu_2^{-1}+L_2^{-1}; or p6, mu_2>-mu_1>0, L_2>mu_1, and max{L_2^{-1}(2+L_1/mu_1),0}<mu_1^{-1}+mu_2^{-1}+L_1^{-1}. Namely, prove that there is a term b independent of N such that (1/2)min_{0<=k<=N}||g_1^k-g_2^k||^2 <= [F(x^0)-F(x^N)]/(aN+b), with a=((L_2+mu_1)(mu_1+mu_2))/((L_2+mu_2)mu_1^2) in p5 and a=((L_1+mu_2)(mu_1+mu_2))/((L_1+mu_1)mu_2^2) in p6, thereby determining the exact asymptotic rates beyond the known non-tight finite-N theorem bounds.

[Section III](https://arxiv.org/abs/2403.16864)

## Result

The decrease on each interval is the sum of Bregman terms, $\int_0^1[(1-t) f_1''(j+t)+t f_2''(j+t)]dt$. The two profiles give respectively $r^2/(2\ell)+M/2$ and $[\ell+b+(\ell-b)^2/(M-b)]/2$, both equal to $p' r^2/2$. This proves $D_N\le p'N$. For $M=\infty$, take finite interior upper curvatures tending to infinity; these are each allowed in the original nonsmooth class and yield the same infimum bound.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
