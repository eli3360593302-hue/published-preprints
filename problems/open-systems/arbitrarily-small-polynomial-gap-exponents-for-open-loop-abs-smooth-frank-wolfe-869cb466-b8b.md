# Arbitrarily small polynomial gap exponents for open-loop abs-smooth Frank–Wolfe

**Independently checked answer**

## Original problem

Let d be an integer with d>=1, let C subset of R^n be nonempty, compact, and convex, let f in C_abs^d(R^n), and let x_0 in C. For each t>=0, let alpha_t=2/(t+2), choose v_t in argmin_{v in C} Delta f(x_t;alpha_t(v-x_t)), where Delta f(x;h) is the abs-linearization of f at x, and set x_{t+1}=(1-alpha_t)x_t+alpha_t v_t. Does there exist a constant K>=0, depending only on this problem instance, such that for every integer t>=1 the generalized Frank-Wolfe gaps satisfy min_{0<=k<=t-1}[-Delta f(x_k;alpha_k(v_k-x_k))/alpha_k] <= (1/t)sum_{k=0}^{t-1}[-Delta f(x_k;alpha_k(v_k-x_k))/alpha_k] <= K/t? This would improve the O(1/sqrt(t)) gap rate proved for the same algorithm with alpha_t=1/sqrt(1+t).

[Section 5, Summary and outlook](https://arxiv.org/abs/2303.09881v2)

## Result

Kreimeier–Pokutta–Walther–Woodstock, [arXiv:2303.09881v2, §5 first open convergence question, §4.2.4 and Algorithm 2](https://arxiv.org/html/2303.09881v2#S5). The prescribed $\alpha_t=2/(t+2)$ and exact gap oracle do not guarantee $\mathcal O(1/t)$ on the stated general abs-smooth class. On a smooth nonconvex quadratic over the two-dimensional Euclidean unit disk, the current, best-so-far, and arithmetic mean Frank–Wolfe gaps, as well as the objective error, can each have order $t^{-p}$ for any prescribed $0<p<1$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
