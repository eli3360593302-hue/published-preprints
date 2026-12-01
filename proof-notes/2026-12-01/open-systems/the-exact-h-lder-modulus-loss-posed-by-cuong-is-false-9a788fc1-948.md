# The exact Hölder modulus loss posed by Cuong is false

[Research question card](../../../problems/open-systems/the-exact-h-lder-modulus-loss-posed-by-cuong-is-false-9a788fc1-948.md)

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

## Proof and verification

Nguyen Duy Cuong, [*Lyusternik–Graves Theorem for Hölder Metric Regularity*, arXiv:2311.16731v1, §6 (iii), PDF p.14](https://arxiv.org/pdf/2311.16731v1#page=14), asks whether the loss \(\mathrm{rg}^{q}F-\mu^q\) can always be attained by a perturbation with \(\operatorname{lip}^{q}f=\mu\). Here both parameters refer to the exact Definitions 1.2–1.3, with the target distance raised to \(q\). The answer is no even where the entire range of prescribed perturbation sizes is attainable.

Fix \(0<q<1\), \(X=(\mathbb R,|x-x'|^q)\), \(Y=(\mathbb R,|y-y'|)\), reference \((0,0)\), and \(F(x)=\{x\}\). The domain metric is complete by subadditivity of the power and equivalence of Cauchy sequences to the usual metric. \(Y\) is a linear translation-invariant metric space and the graph is closed. The modulus \(\mathrm{rg}^{q}F(0,0)=1\) exactly because the two distances in the defining inequality are equal. The norm of a perturbation satisfies
\[
 \operatorname{lip}^{q} f(0)
    =\bigl[\operatorname{lip}^{1}_{\rm usual} f(0)\bigr]^q,
\]
by raising the ordinary difference quotient to \(q\) and taking its supremum on a neighborhood, then the infimum over neighborhoods.

Let \(0<\mu<1\) and suppose the required \(\operatorname{lip}^{q} f(0)=\mu\) holds, with \(f(0)=0\). For every \(\mu^{1/q}<k<1\), shrink to an ordinary interval about zero on which \(|f(x)-f(x')|\le k|x-x'|\). \(H(x)=x+f(x)\) is strictly increasing there with \(|H(x)-H(x')|\ge(1-k)|x-x'|\). It is continuous and its range on the interval contains an open interval about zero. Thus for each sufficiently small target \(y\) there is a local inverse \(x_y\), and for \(x\) near 0,
\[
 d_X(x,H^{-1}(y))\ \le\ |x-x_y|^q
       \ \le\ (1-k)^{-q}|H(x)-y|^q .
\]
Any extra inverse values outside the local interval only improve this estimate. Consequently
\[
 \mathrm{rg}^{q}(F+f)(0,0)\ \ge\ (1-\mu^{1/q})^q,
\]
by letting \(k\downarrow\mu^{1/q}\). This lower bound is achieved by the admissible linear perturbation \(f(x)=-\mu^{1/q}x\), for which the defining distance ratio is constant. Thus it is the exact best possible modulus after such a perturbation in this example.

In particular \(q=1/2,\mu=1/2\) gives the exact infimum \(\sqrt3/2\), while the question's requested equality is \(1-1/\sqrt2<\sqrt3/2\). The contradiction persists even if one interprets the \(\mu\) in the prose as the unpowered ordinary Lipschitz constant: in that interpretation the infimum in this example is \(\sqrt{1-1/2}\), still above \(1-\sqrt{1/2}\).

A separate obstruction occurs with both domain and target carrying their usual norm distances. Put \(q=1/2\) and \(F(x)=\{x|x|\}\). For all \(x,x'\), \(|x|x-x'|x'||\ge |x-x'|^2/2\), by the ordered same-sign difference of squares or the opposite-sign bound \(x^2+(x')^2\ge(|x|+|x'|)^2/2\). Equality occurs for \(x'=-x\). The scalar homeomorphism therefore has \(\mathrm{rg}^{1/2}F=1/\sqrt2\) at zero. A finite \(\operatorname{lip}^{1/2}f\) would imply \(|f(x)-f(x')|\le K|x-x'|^2\) on an interval, hence local constancy by partitioning the interval between any two points into \(n\) equal pieces and sending \(n\to\infty\). On this example even the prescribed positive perturbation modulus is impossible. The first example supplies the stronger obstruction to the loss with nonempty prescribed class.

The paper itself cites the [Gfrerer–Kruger Asplund result for \(q=1\)](https://doi.org/10.1007/s11228-023-00681-4). That is a different order, and the argument above does not decide remaining \(q=1\) general metric questions. The arXiv version record and targeted exact-title, follow-up, GitHub and Lean searches did not locate the same Hölder sharpness failure in the primary sources checked.
