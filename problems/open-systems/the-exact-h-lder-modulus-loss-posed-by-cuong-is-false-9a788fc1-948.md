# The exact Hölder modulus loss posed by Cuong is false

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-exact-h-lder-modulus-loss-posed-by-cuong-is-false-9a788fc1-948.md)

**Independently checked answer**

## Original problem

Let q∈(0,1], let X be a complete metric space and Y a linear space with a shift-invariant metric, and let F:X⇉Y have graph closed near (x̄,ȳ)∈gph F. Define rg^qF(x̄,ȳ) as the supremum of all τ>0 for which, on some neighborhoods of x̄ and ȳ, τd(x,F^{-1}(y))≤d(y,F(x))^q for every x and y. For a single-valued f:X→Y, define lip^qf(x̄) as the infimum of all τ>0 for which d(f(x),f(x'))^q≤τd(x,x') holds for all x,x' in some neighborhood of x̄, and set (F+f)(x):={z+f(x):z∈F(x)}. If rg^qF(x̄,ȳ)<+∞, then for every μ∈[0,rg^qF(x̄,ȳ)], does there exist a single-valued mapping f:X→Y with f(x̄)=0 and lip^qf(x̄)=μ such that rg^q(F+f)(x̄,ȳ)=rg^qF(x̄,ȳ)−μ^q?

[Section 6](https://arxiv.org/abs/2311.16731)

## Result

Let $0<\mu<1$ and suppose the required $\operatorname{lip}^{q} f(0)=\mu$ holds, with $f(0)=0$. For every $\mu^{1/q}<k<1$, shrink to an ordinary interval about zero on which $|f(x)-f(x')|\le k|x-x'|$. $H(x)=x+f(x)$ is strictly increasing there with $|H(x)-H(x')|\ge(1-k)|x-x'|$. It is continuous and its range on the interval contains an open interval about zero. Thus for each sufficiently small target $y$ there is a local inverse $x_y$, and for $x$ near 0,

$$
d_X(x,H^{-1}(y))\ \le\ |x-x_y|^q
       \ \le\ (1-k)^{-q}|H(x)-y|^q .
$$

Any extra inverse values outside the local interval only improve this estimate. Consequently

$$
\mathrm{rg}^{q}(F+f)(0,0)\ \ge\ (1-\mu^{1/q})^q,
$$

by letting $k\downarrow\mu^{1/q}$. This lower bound is achieved by the admissible linear perturbation $f(x)=-\mu^{1/q}x$, for which the defining distance ratio is constant. Thus it is the exact best possible modulus after such a perturbation in this example.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
