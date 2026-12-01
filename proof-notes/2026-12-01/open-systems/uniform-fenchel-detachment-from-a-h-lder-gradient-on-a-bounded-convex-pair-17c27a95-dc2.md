# Uniform Fenchel detachment from a Hölder gradient on a bounded convex pair

[Research question card](../../../problems/open-systems/uniform-fenchel-detachment-from-a-h-lder-gradient-on-a-bounded-convex-pair-17c27a95-dc2.md)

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

## Proof and verification

Sumiya Baasandorj, Simone Di Marino and Augusto Gerolin, [arXiv:2506.09302v1, Remark 3.4, last sentence](https://arxiv.org/html/2506.09302#S3.SS1). Answer: yes, for the full hypotheses of their Lemma 3.3 with a uniform \(\alpha\)-Hölder seminorm, including the original free choice of \(v\) majorizing the conjugate.

**Scope.** Let \(\Omega_X,\Omega_Y\subset\mathbb R^n\) be nonempty bounded convex open sets, let \(u:\Omega_X\to\mathbb R\) be convex and differentiable, and assume \(\nabla u(\Omega_X)=\Omega_Y\) and \([\nabla u]_{\alpha,\Omega_X}=L<\infty\), \(0<\alpha\le1\). Let \(v\) obey \(u(x)+v(y)\ge x\cdot y\) on this pair. Set \(p=1+1/\alpha\), let \(D=\operatorname{diam}(\Omega_X)\), and choose a ball \(\overline B(w,r)\subset\Omega_X\). Then for all \(x\in\Omega_X\), \(y\in\Omega_Y\),
\[
u(x)+v(y)-x\cdot y \ \ge\
\frac{r}{p}\left(\frac r{2 L D^{1+\alpha}}\right)^{1/\alpha}
\lVert y-\nabla u(x)\rVert^{p}.
\]
Here \(L>0\) in positive dimension because its gradient image is open and nonempty. A singleton-gradient degenerate interpretation makes every right side zero. The constant is explicit and may be nonsharp.

## 1. Two probes in the same primal domain

Write \(U^*(y)=\sup_{a\in\Omega_X}(a\cdot y-u(a))\), where \(U=u\) on \(\Omega_X\) and \(+\infty\) outside, and set
\[
B(a,q)=u(a)+U^*(q)-a\cdot q.
\]
For \(q=\nabla u(b)\) the supremum is attained at \(b\) by the supporting-plane inequality. In particular, with \(q_0=\nabla u(a)\), \(q_1=\nabla u(b)\), \(\delta=q_1-q_0\),
\[
B(a,q_1)+B(b,q_0)=(b-a)\cdot\delta\ge0.
\]
All of these comparisons use the restricted conjugate over the original domain. For any \(z,z'\in\Omega_X\), integration of the Hölder gradient on their segment gives
\[
u(z')\le u(z)+\nabla u(z)\cdot(z'-z)+L\|z'-z\|^{1+\alpha}.
\]
The stronger factor \(L/(1+\alpha)\) is unnecessary here. When \(\delta\ne0\), write \(e=\delta/\|\delta\|\), choose \(a_t=a+t(w+re-a)\), \(b_t=b+t(w-re-b)\), \(0\le t\le1\). Both probes are feasible by primal convexity, and each displacement is at most \(tD\). Use \(a_t\) and \(b_t\) in the two respective suprema:
\[
\begin{aligned}
B(a,q_1)&\ge t\delta\cdot(w+re-a)-L(tD)^{1+\alpha},\\
B(b,q_0)&\ge-t\delta\cdot(w-re-b)-L(tD)^{1+\alpha}.
\end{aligned}
\]
On summing, the two projections total \(t\delta\cdot(b-a)+2rt\|\delta\|\). Their first term is nonnegative and hence
\[
(b-a)\cdot\delta\ge 2rt\|\delta\|-2LD^{1+\alpha}t^{1+\alpha}.
\]
Use \(t=(r\|\delta\|/(2LD^{1+\alpha}))^{1/\alpha}\). It lies in \([0,1]\) because \(\|\delta\|\le LD^\alpha\) and \(r\le D\). With \(c_0=r(r/(2LD^{1+\alpha}))^{1/\alpha}\) the preceding bound is exactly
\[
(b-a)\cdot(\nabla u(b)-\nabla u(a))
\ge c_0\|\nabla u(b)-\nabla u(a)\|^p.
\]
The \(\delta=0\) case is immediate. This step uses no convexity of the gradient image and is valid up to the same uniform constant arbitrarily close to the primal boundary.

## 2. Return to the original one-sided gap

Fix \(a\in\Omega_X\), write \(q_0=\nabla u(a)\) and \(\delta=y-q_0\). The original convex image condition and surjectivity guarantee that every \(q_s=q_0+s\delta\), \(0\le s\le1\), has at least one preimage \(b_s\in\Omega_X\). There is no injectivity or regularity assumption on the inverse. The equality \(U^*(q_s)=b_s\cdot q_s-u(b_s)\) gives \(b_s\in\partial U^*(q_s)\) by using \(b_s\) as a competitor at any other dual point. The function \(g(s)=U^*(q_0+s\delta)\) is finite and convex on an open interval containing \([0,1]\): the dual segment extends slightly in the open set \(\Omega_Y\), and every point of it is an attained finite support value. Thus \(g\) is absolutely continuous on \([0,1]\). At differentiability points \(g'(s)=b_s\cdot\delta\) for any such preimage (the one-dimensional subgradient contains this projected value). Section 1 yields
\[
g'(s)-a\cdot\delta\ge c_0s^{p-1}\|\delta\|^p,\qquad\text{for a.e. }s\in(0,1).
\]
Integration and attainment at \(a\) give \(B(a,y)\ge(c_0/p)\|\delta\|^p\). Finally \(v(y)\ge U^*(y)\) by the original pointwise constraint. This proves the estimate without boundary regularity, without passing to a whole-space convex extension, and without changing the admissible \(v\).

The mechanism is the common interior ball for the *paired* gradient comparison, followed by integration over a legal segment of dual data to recover the one-sided inequality. The exponent is generally optimal in this class: in one dimension use \(\Omega_X=(-1,1)\) and \(u(t)=|t|^{1+\alpha}/(1+\alpha)\), whose gradient range is \((-1,1)\); at \(a=0\) the gap for \(v=U^*\) is \(|y|^p/p\) for every \(y\in(-1,1)\). A lower exponent cannot hold with a positive constant.

## Closest sources and exact gap

The original Lemma 3.3 has the Lipschitz case and an interior result for \(x\) in a fixed compact subset; the following Remark 3.4 proves the whole-space equivalence and expressly poses the bounded-domain extension. The proof here does not require a full-space probe or extend \(u\) with its Hölder gradient. The original version and Baasandorj's and Gerolin's research listings give the same preprint; no successor resolving the exact last question of Remark 3.4 was located. The open-domain Baillon–Haddad results [1904.04885](https://arxiv.org/abs/1904.04885), [2204.00282](https://arxiv.org/abs/2204.00282) concern the Lipschitz threshold. The 2026 [2601.05130v2](https://arxiv.org/abs/2601.05130v2) successor concerns uniform regularity for a different transport regularization and does not supply the original conjugate detachment on arbitrary bounded convex pairs. Targeted author, arXiv, and GitHub/Lean searches did not reveal an exact prior.
