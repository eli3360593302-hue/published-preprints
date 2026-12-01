# The boosted DCA bound is attained in one dimension for every parameter

[Research question card](../../../problems/open-systems/the-boosted-dca-bound-is-attained-in-one-dimension-for-every-parameter-82463029-91e.md)

## Original problem

For every dimension n in N, every 0 <= mu < L < infinity, every N in N, and every fixed boosted step length 0 <= alpha <= min{1,2mu/L}, let kappa:=mu/L and consider f=f_1-f_2 on R^n, where f_1,f_2 are closed proper convex functions in F_{mu,L}(R^n) (that is, x -> f_i(x)-mu||x||^2/2 and x -> L||x||^2/2-f_i(x) are convex) and f^star:=inf_{x in R^n} f(x) is finite. Starting from x^1, perform N boosted-DCA steps by choosing g_2^k in partial f_2(x^k), choosing y^k in argmin_x {f_1(x)-f_2(x^k)-<g_2^k,x-x^k>}, and setting x^{k+1}=y^k+alpha(y^k-x^k). Is the bound min_{1<=k<=N+1} ||nabla f(x^k)||^2/L <= (f(x^1)-f^star)/((1+kappa alpha)N+1/(2(1-kappa))) tight for every such (mu,L,alpha,N), i.e. does an admissible instance attain equality? Equivalently in the paper's SDP performance-estimation formulation with mu_1=mu_2=mu and L_1=L_2=L, is its optimal value exactly L(f(x^1)-f^star)/((1+kappa alpha)N+1/(2(1-kappa))), with the appendix construction yielding a rank-one optimal SDP solution?

[Section 6](https://arxiv.org/abs/2510.16569)

## Result

For every $n\ge1$, $0\le\mu<L<\infty$, $0\le\alpha\le\min(1,2\mu/L)$, iteration count $N$, and prescribed positive initial gap $\Delta$, the original symmetric-class bound is attained by a legitimate boosted-DCA trajectory in $\mathbb R^n$. The corresponding PEP (4) has exactly the conjectured value and a rank-one optimum. This verifies the authors' Appendix construction; the zero-boost and zero-strong-convexity endpoints use the same formulas.

## Proof and verification

Full affirmative answer to Abbaszadehpeivasti, de Klerk and Taylor, [arXiv:2510.16569v2 §6 item 5 and Appendix](https://arxiv.org/html/2510.16569v2#S6), [Optimization Letters 20 (2026), 1319–1342](https://doi.org/10.1007/s11590-026-02305-w).

**Scope.** For every $n\ge1$, $0\le\mu<L<\infty$, $0\le\alpha\le\min(1,2\mu/L)$, iteration count $N$, and prescribed positive initial gap $\Delta$, the original symmetric-class bound is attained by a legitimate boosted-DCA trajectory in $\mathbb R^n$. The corresponding PEP (4) has exactly the conjectured value and a rank-one optimum. This verifies the authors' Appendix construction; the zero-boost and zero-strong-convexity endpoints use the same formulas.

Let $\kappa=\mu/L$ and set
$$
 D=(1+\kappa\alpha)N+\frac{1}{2(1-\kappa)},\qquad
 s=\sqrt{L\Delta/D},\qquad \delta=s/L,\qquad q=1+\kappa\alpha.
$$
Take the Appendix points $x^1=0$, $x^k=-(k-1)(1+\alpha)\delta$ for $1\le k\le N+1$, $y^k=x^k-\delta$, $z^k=x^k-\alpha\delta$, and $x^\star=x^{N+1}-s/(L-\mu)$. They obey
$$
 x^{k+1}\le y^k\le z^k\le x^k,\quad
 y^k-x^{k+1}=\alpha\delta,\quad
 z^k-y^k=(1-\alpha)\delta,\quad
 x^k-z^k=\alpha\delta .
\tag{1}
$$

Here is the Appendix interpolation in derivative-slope form. On $[x^{k+1},x^k]$, the continuous function $g_1$ has slope $\mu$ from $x^{k+1}$ to $y^k$, then slope $L$ to $x^k$. The function $g_2$ has slope $L$ from $x^{k+1}$ to $z^k$, then slope $\mu$ to $x^k$. Start $g_1(0)=s$, $g_2(0)=0$ and integrate these slopes toward the left. Each slope integral over an entire block is $(L+\alpha\mu)\delta=qs$, so at each $x^k$ the difference is $s$ and $g_2(x^k)=-(k-1)qs$. Continue with slopes $L,\mu$ respectively on $[x^\star,x^{N+1}]$ and with the common slope $\mu$ to its left. Continue with common slope $L$ on $[0,\infty)$. Define $f_i(x)=\int_{x^\star}^x g_i(t)\,dt$. These functions are $C^1$ on all of $\mathbb R$. Since each $g_i$ has slope between $\mu$ and $L$ on every piece, $f_i-\mu x^2/2$ and $Lx^2/2-f_i$ are convex. Thus both functions are in $\mathcal F_{\mu,L}$.

The slope-$L$ stretch from $y^k$ to $x^k$ gives $g_1(y^k)=g_1(x^k)-L\delta=g_2(x^k)$. This is the original exact convex-subproblem condition. For $\mu>0$ it determines the unique solution. When $\mu=0$, the allowed region forces $\alpha=0$, all flat algorithmic pieces have length zero, and $g_1$ is strictly increasing on $[x^\star,\infty)$ with the targeted values strictly above $g_1(x^\star)$. The same uniqueness holds there. The boosted step $y^k+\alpha(y^k-x^k)$ gives exactly $x^{k+1}$.

Set $f=f_1-f_2$. Its derivative is zero to the left of $x^\star$, rises linearly from zero to $s$ on the terminal segment $[x^\star,x^{N+1}]$, and is constant $s$ to the right of zero. On each block (1), from left to right, it starts at $s$, falls by $a=(L-\mu)\alpha\delta$, stays at $s-a$ for length $(1-\alpha)\delta$, and rises back to $s$. Thus it is everywhere nonnegative because $a\le s$. This verifies the global infimum $f^\star=f(x^\star)=0$. The integral of the deficit relative to $s$ on a block equals
$$
 a\left(\frac{\alpha\delta}{2}+(1-\alpha)\delta+
         \frac{\alpha\delta}{2}\right)=a\delta .
$$
Therefore
$$
 f(x^k)-f(x^{k+1})
   =s(1+\alpha)\delta-a\delta
   =\frac{(1+\kappa\alpha)s^2}{L},
 \qquad
 f(x^{N+1})-f^\star=\frac{s^2}{2(L-\mu)} .
$$
It follows that $f(x^1)-f^\star=s^2D/L=\Delta$ and
$$
 \min_{1\le k\le N+1}\frac{|f'(x^k)|^2}{L}=\frac{s^2}{L}=\frac{\Delta}{D}.
$$
The calculation includes empty pieces at $\alpha=0$, coincident breakpoints at $\alpha=1$, and a terminal segment only when $N=0$ is allowed. For $n>1$, add the same $L\|x_\perp\|^2/2$ to both functions and start with $x_\perp^1=0$. All iterates remain on the first axis and preserve every equality. The zero-gap case has upper and lower value zero.

For PEP (4), the one-dimensional functions supply the finite interpolation data, satisfy all algorithmic equalities and obey (5) by the descent lemma, also following from the $(L-\mu)$-Lipschitz derivative of $f$ and its true global lower bound. Their Gram matrix has rank at most one and is nonzero for $\Delta>0$. The original §3 proves its upper bound by combining constraints of SDP (4), so it bounds the relaxation itself. The actual sample attains it. The optimal SDP value is $s^2=L\Delta/D$ with the asserted rank-one witness.

Prior check. The Appendix already provides the general candidate, its special one-iteration example and a list of putatively binding SDP equations. The published §6 item 5 still conjectures tightness for the full allowed range. The analytic completion above verifies the candidate's global function class, exact algorithm, infimum and integral value directly. Previous known tightness at $\alpha=0$ is credited in the source to Abbaszadehpeivasti, de Klerk and Zamani, [JOTA 2024, Theorem 3.1](https://doi.org/10.1007/s10957-023-02199-z). The [authors' public code](https://github.com/PerformanceEstimation/Boosted-DCA) contains numerical PEP checks and one-iteration Lyapunov verification, with no proof of general sharpness located in its README or issue and pull-request pages.
