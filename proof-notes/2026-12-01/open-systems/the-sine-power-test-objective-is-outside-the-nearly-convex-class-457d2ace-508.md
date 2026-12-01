# The sine-power test objective is outside the nearly convex class

[Research question card](../../../problems/open-systems/the-sine-power-test-objective-is-outside-the-nearly-convex-class-457d2ace-508.md)

## Original problem

Let J:R->R be J(x)=x^2/2-2 integral_0^x t(sin t)^14 dt. Does there exist constants 0<alpha<=L such that J has the unique global minimizer x*=0, |J'(x)|<=L|x| for every x in R, and beta(J,0,alpha)<= (1/4)sqrt(alpha^5/L^3), where beta(J,0,alpha)=inf_{g in P_alpha(0,J(0))} sup_{x!=0} 2|J(x)-g(x)|/x^2 and P_alpha(0,J(0)) is the set of all g in C^1(R) satisfying g(0)=J(0) and g'(x)x>=alpha x^2 for every x in R? Equivalently, is J^1_{7,1} (alpha,L)-nearly convex for some 0<alpha<=L under the paper's definition?

[Section 6.1](https://arxiv.org/abs/2505.03222)

## Result

The objective $J_{7,1}^1$ in Eq. (6.2) is not $(\alpha,L)$-nearly convex for any $0<\alpha\le L$ in Definition 3.3, with the authors' full infimum over $C^1$ comparison functions. The same argument excludes $J_{n,1}^1$ for every integer $1\le n\le7$.

## Proof and verification

Negative answer to Shao, Bao and Chen, [arXiv:2505.03222v2 §6.1, following Eq. (6.2)](https://arxiv.org/html/2505.03222v2#S6.SS1).

**Scope.** The objective $J_{7,1}^1$ in Eq. (6.2) is not $(\alpha,L)$-nearly convex for any $0<\alpha\le L$ in Definition 3.3, with the authors' full infimum over $C^1$ comparison functions. The same argument excludes $J_{n,1}^1$ for every integer $1\le n\le7$.

Write
$$
 f(t)=\tfrac12t^2-2\int_0^t u\sin^{14}(u)\,du .
$$
This function is even, so a unique global minimizer, as required by Definition 3.3(a), must be $0$. Assume that requirement holds. A comparator $g\in\mathcal P_\alpha(0,f(0))$ from Definition 3.1 has $g'(t)\ge\alpha t$ for $t>0$. If its normalized error is $c=\sup_{t\ne0}2|f(t)-g(t)|/t^2$, then for $0<x<y$,
$$
 \frac{\alpha}{2}(y^2-x^2)
 \le g(y)-g(x)\le f(y)-f(x)+\frac{c}{2}(x^2+y^2).
$$
This yields a necessary bound for the infimum itself, without any attainment assumption:
$$
 \beta(f,0,\alpha)\ge
 \alpha\,\frac{y^2-x^2}{x^2+y^2}
 +\frac{2(f(x)-f(y))}{x^2+y^2}.
\tag{1}
$$

Set $x=5\pi/12$ and $y=7\pi/12$. Every $t\in[x,y]$ satisfies $\sin(t)\ge\cos(\pi/12)>0$. The rational comparison $\sqrt 3>12/7$ follows by squaring, so
$$
 \cos^2(\pi/12)=\frac{2+\sqrt 3}{4}>\frac{13}{14},
 \qquad
 \sin^{14}(t)>\left(\frac{13}{14}\right)^7>
 1-\frac7{14}=\tfrac12 .
$$
The last strict Bernoulli inequality follows from strict convexity of $z\mapsto z^7$ on $(0,\infty)$. Hence $f'(t)=t(1-2\sin^{14}(t))<0$ on $[x,y]$, so $f(x)>f(y)$. The first ratio in (1) equals $(49-25)/(49+25)=12/37>1/4$. Thus $\beta(f,0,\alpha)>12\alpha/37>\alpha/4$. By contrast, Eq. (3.2) in the one-dimensional Definition 3.3 requires
$$
 \beta(f,0,\alpha)\le \frac{\alpha}{4}(\alpha/L)^{3/2}\le\frac{\alpha}{4}.
$$
This contradiction answers the original question. When $1\le n\le7$, $\sin^{2n}(t)\ge\sin^{14}(t)$ on $[x,y]$, so the same strict sign and proof apply. The obstruction is to the sufficient regularity condition for the numerical example. It leaves the behavior of the actual noisy algorithms as a separate question.

Prior check. [Version 2, §6.1](https://arxiv.org/html/2505.03222v2#S6.SS1) expressly leaves the exact objective unresolved and proves a positive result for the separate $n=112,k=2$ case. The sufficient family in Example 3.2 does not include $n=7,k=1$. Exact arXiv identifier, objective formula, authors, and exact-example public code searches returned the source and literature about other definitions of near convexity, without a directly matching answer.
