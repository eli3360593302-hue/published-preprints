# Difference-of-convex functions can amplify a uniform subgradient selection error

[Research question card](../../../problems/open-systems/difference-of-convex-functions-can-amplify-a-uniform-subgradient-selection-error-a1b789b1-88a.md)

## Original problem

Let Ω⊆R^d be open. Theorem 1 proves that if f_1,f_2:Ω→R are locally weakly convex—meaning that for every x∈Ω and each i∈{1,2}, there are ε>0 and λ<∞ such that y↦f_i(y)+(λ/2)||y||^2 is convex on B(x;ε)—then, for every pair of pointwise selections g_i(x)∈∂f_i(x) of their Fréchet subdifferentials, sup_{x∈Ω} H(∂f_1(x),∂f_2(x))≤sup_{x∈Ω}||g_1(x)-g_2(x)||, where H is Hausdorff distance. Does this same inequality hold for real-valued difference-of-convex functions f_1,f_2:Ω→R (with their Fréchet subdifferentials) whenever pointwise selections g_i(x)∈∂f_i(x) exist for every x∈Ω?

[Section 7](https://arxiv.org/abs/2405.10289)

## Result

, Feng Ruan [arXiv:2405.10289v6](https://arxiv.org/html/2405.10289v6), Theorem 1 and §7's opening question. Its deterministic bound fails for differences of convex functions with everywhere nonempty Fréchet subdifferentials, even on the whole plane. No finite universal linear factor is possible.

## Proof and verification

**Scope.** Feng Ruan [arXiv:2405.10289v6](https://arxiv.org/html/2405.10289v6), Theorem 1 and §7's opening question. Its deterministic bound fails for differences of convex functions with everywhere nonempty Fréchet subdifferentials, even on the whole plane. No finite universal linear factor is possible.

For $0<\delta<1$ write $r(x,y)=\sqrt{x^2+y^2}$ and set $f=y^2/r$, $g=f+\delta r$ off zero, both zero at the origin.

For a homogeneous function $h(r,\theta)=r a(\theta)$ the gradient $a e_r+a' e_\theta$ has zero radial derivative and tangential derivative $(a+a'') e_\theta/r$. For $f+r$, the profile $a=1+\sin^2\theta$ gives $a+a''=\frac32(1+\cos 2\theta)\ge0$, proving convexity on every line avoiding the origin. On any line through the origin, the two halves are linear and the derivative only increases through zero because both radial profile values are nonnegative. Hence $f+r$ is convex. Thus $f=(f+r)-r$ and $g=(f+r)-(1-\delta)r$ are real-valued DC functions. They are semialgebraic and smooth off zero. Their gradients are uniformly bounded off the origin, giving global Lipschitz continuity by integrating along line segments, split at the origin if necessary.

At zero the Fréchet subdifferential of a positively homogeneous function is exactly the set of linear functionals dominated by the function everywhere. For necessity test the same point scaled to zero; for sufficiency use the global inequality. If $(a,b)\in \hat{\partial} f(0)$, the directions $(\pm1,0)$ force $a=0$, and the unit directions $(\sqrt{1-s^2},s)$ give $bs\le s^2$ for all signed $s$ near zero. This forces $b=0$. Since $f\ge0$, the first subdifferential is $\{0\}$. The second contains zero and also $(0,2\sqrt\delta)$: for every unit vector $z$ with second coordinate $s$, 
\[
g(z)- 2\sqrt\delta\,s=s^2+\delta-2\sqrt\delta\,s=(s-\sqrt\delta)^2\ge0.
\]
The Hausdorff distance at the origin is therefore at least $2\sqrt\delta$.

Select the ordinary gradients off zero and zero at zero for both functions, well-defined selections of the Fréchet subdifferentials throughout the plane. Off zero the difference is $\delta\nabla r$ and has norm exactly $\delta$. Thus the ratio between the two sides in Theorem 1 is at least $2/\sqrt\delta\to\infty$. For both functions, tangential Hessian eigenvalues tend to $-\infty$ along directions with $\cos 2\theta=-1$ as $r\to0$, so this does not contradict the locally weakly convex theorem.

[Original §7](https://arxiv.org/html/2405.10289v6#S7) explicitly suggests the DC extension of Theorem 1. [Tian–Royset, arXiv:2511.16568](https://arxiv.org/abs/2511.16568) prove different failures of uniform probabilistic laws that do not imply a failure of deterministic reduction for a pair of functions. [Ye et al., ICML](https://proceedings.mlr.press/v267/ye25c.html) concern pointwise stochastic subdifferential estimation and a different support-function comparison. ePrint, title, author, follow-up and GitHub/Lean search located no same-contract deterministic counterexample.
