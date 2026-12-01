# Uniform Fenchel detachment from a Hölder gradient on a bounded convex pair

[Read the full proof](../../proof-notes/2026-12-01/open-systems/uniform-fenchel-detachment-from-a-h-lder-gradient-on-a-bounded-convex-pair-17c27a95-dc2.md)

**Independently checked answer**

## Original problem

Let Ω_X,Ω_Y ⊂ R^n be bounded convex open sets, let u:Ω_X→R be convex with ∇u(Ω_X)=Ω_Y, and let v:Ω_Y→R be convex and satisfy u(x)+v(y)≥<x,y> for every (x,y)∈Ω_X×Ω_Y. Fix α∈(0,1] and assume that ∇u is uniformly α-Hölder on Ω_X, i.e. [∇u]_{α;Ω_X}:=sup_{x≠x'∈Ω_X}|∇u(x)-∇u(x')|/|x-x'|^α<∞, and that ∇u(Ω_X)=Ω_Y is convex. With p=(1+α)/α, must there exist C>0, independent of x∈Ω_X and y∈Ω_Y, such that u(x)+v(y)-<x,y>≥C|y-∇u(x)|^p for all (x,y)∈Ω_X×Ω_Y?

[Remark 3.4](https://arxiv.org/abs/2506.09302)

## Result

Let $\Omega_X,\Omega_Y\subset\mathbb R^n$ be nonempty bounded convex open sets, let $u:\Omega_X\to\mathbb R$ be convex and differentiable, and assume $\nabla u(\Omega_X)=\Omega_Y$ and $[\nabla u]_{\alpha,\Omega_X}=L<\infty$, $0<\alpha\le1$. Let $v$ obey $u(x)+v(y)\ge x\cdot y$ on this pair. Set $p=1+1/\alpha$, let $D=\operatorname{diam}(\Omega_X)$, and choose a ball $\overline B(w,r)\subset\Omega_X$. Then for all $x\in\Omega_X$, $y\in\Omega_Y$,

$$
u(x)+v(y)-x\cdot y \ \ge\
\frac{r}{p}\left(\frac r{2 L D^{1+\alpha}}\right)^{1/\alpha}
\lVert y-\nabla u(x)\rVert^{p}.
$$

Here $L>0$ in positive dimension because its gradient image is open and nonempty. A singleton-gradient degenerate interpretation makes every right side zero. The constant is explicit and may be nonsharp.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
