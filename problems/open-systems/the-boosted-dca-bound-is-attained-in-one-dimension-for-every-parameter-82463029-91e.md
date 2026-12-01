# The boosted DCA bound is attained in one dimension for every parameter

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-boosted-dca-bound-is-attained-in-one-dimension-for-every-parameter-82463029-91e.md)

**Independently checked answer**

## Original problem

For every dimension n in N, every 0 <= mu < L < infinity, every N in N, and every fixed boosted step length 0 <= alpha <= min{1,2mu/L}, let kappa:=mu/L and consider f=f_1-f_2 on R^n, where f_1,f_2 are closed proper convex functions in F_{mu,L}(R^n) (that is, x -> f_i(x)-mu||x||^2/2 and x -> L||x||^2/2-f_i(x) are convex) and f^star:=inf_{x in R^n} f(x) is finite. Starting from x^1, perform N boosted-DCA steps by choosing g_2^k in partial f_2(x^k), choosing y^k in argmin_x {f_1(x)-f_2(x^k)-<g_2^k,x-x^k>}, and setting x^{k+1}=y^k+alpha(y^k-x^k). Is the bound min_{1<=k<=N+1} ||nabla f(x^k)||^2/L <= (f(x^1)-f^star)/((1+kappa alpha)N+1/(2(1-kappa))) tight for every such (mu,L,alpha,N), i.e. does an admissible instance attain equality? Equivalently in the paper's SDP performance-estimation formulation with mu_1=mu_2=mu and L_1=L_2=L, is its optimal value exactly L(f(x^1)-f^star)/((1+kappa alpha)N+1/(2(1-kappa))), with the appendix construction yielding a rank-one optimal SDP solution?

[Section 6](https://arxiv.org/abs/2510.16569)

## Result

For every $n\ge1$, $0\le\mu<L<\infty$, $0\le\alpha\le\min(1,2\mu/L)$, iteration count $N$, and prescribed positive initial gap $\Delta$, the original symmetric-class bound is attained by a legitimate boosted-DCA trajectory in $\mathbb R^n$. The corresponding PEP (4) has exactly the conjectured value and a rank-one optimum. This verifies the authors' Appendix construction; the zero-boost and zero-strong-convexity endpoints use the same formulas.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
