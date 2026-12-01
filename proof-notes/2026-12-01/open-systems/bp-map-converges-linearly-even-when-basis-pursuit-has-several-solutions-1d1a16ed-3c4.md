# BP-MAP converges linearly even when basis pursuit has several solutions

[Research question card](../../../problems/open-systems/bp-map-converges-linearly-even-when-basis-pursuit-has-several-solutions-1d1a16ed-3c4.md)

## Original problem

Let $A\in\mathbb R^{m\times n}$ have full row rank and let $b=Ax^\ast$ for some $x^\ast\in\mathbb R^n$. Define $\mathcal M=\{x\in\mathbb R^n:Ax=b\}$, let $\bar r=\min\{\|x\|_1:x\in\mathcal M\}$, and let $\mathcal S=\{x\in\mathcal M:\|x\|_1=\bar r\}$. Generate BP-MAP by $r_0=0$, $z^0=0$, and, for every $k\ge0$, $x^k=P_{\mathcal M}(z^k)$, $d^k=z^k-x^k$, $r_{k+1}=r_k+\|d^k\|_2$, and $z^{k+1}=\lim_{j\to\infty}(P_{\mathcal B^{k+1}}P_{\mathcal M})^j(z^k)$, where $\mathcal B^{k+1}=\{z\in\mathbb R^n:\|z\|_1\le r_{k+1}\}$ and $P_C$ denotes Euclidean projection onto $C$. Without assuming that $\mathcal S$ is a singleton, prove that $(x^k)_{k\ge0}$ is quasi-Fejér with respect to $\mathcal S$, i.e. that there exists a sequence $(\varepsilon_k)_{k\ge0}\subset[0,\infty)$ with $\sum_{k=0}^\infty\varepsilon_k<\infty$ such that, for every $s\in\mathcal S$ and every $k\ge0$, $\|x^{k+1}-s\|_2^2\le\|x^k-s\|_2^2+\varepsilon_k$, and consequently that $(x^k)$ (and hence $(z^k)$) converges to a solution of basis pursuit.

[Section 3](https://arxiv.org/abs/2508.15026)

## Result

, Behling et al., [arXiv:2508.15026v1](https://arxiv.org/html/2508.15026v1#S3), §3, Algorithm 1 with exact inner alternating-projection limits and its original radius updates. For every full-row-rank matrix $A$ and consistent $b$, the two outer sequences converge to a common basis-pursuit solution. We prove the original quasi-Fejér conjecture uniformly over its whole solution set, and in addition linear convergence to the selected point.

## Proof and verification

**Scope.** Behling et al., [arXiv:2508.15026v1](https://arxiv.org/html/2508.15026v1#S3), §3, Algorithm 1 with exact inner alternating-projection limits and its original radius updates. For every full-row-rank matrix $A$ and consistent $b$, the two outer sequences converge to a common basis-pursuit solution. We prove the original quasi-Fejér conjecture uniformly over its whole solution set, and in addition linear convergence to the selected point.

Let $M=\{x:Ax=b\}$, $B_r=\{z:\|z\|_1\le r\}$, $\bar r=\min_M\|x\|_1$, $S=M\cap B_{\bar r}$, and $Z_r=\operatorname{argmin}_{z\in B_r}\operatorname{dist}(z,M)$. The case $\bar r=0$ is the zero iterate throughout. For $0\le r\le \bar r$ write $\delta_r=\bar r-r$ and $D_r=\min_{z\in B_r}\operatorname{dist}(z,M)$. For every $s\in S$, $(r/\bar r)s\in B_r$, so $D_r\le \delta_r$. Conversely, if $z\in Z_r,\ x=P_M z$, then $\bar r\le\|x\|_1\le r+\sqrt n\,D_r$. Hence $D_r\ge\delta_r/\sqrt n$. The original update $r_{k+1}=r_k+D_{r_k}$ satisfies
\[
 0\le\delta_{r_{k+1}}\le(1-1/\sqrt n)\delta_{r_k}.
\]
This also follows directly at $k=0$ since $z^0=0$ minimizes distance on $B_0$. At any radius reaching $\bar r$, inner MAP is the usual consistent algorithm and every subsequent outer iterate is its output in $S$.

## Uniformly approximate every optimal point by a fixed point at the smaller radius

Put $E=A^\top(AA^\top)^{-1}$, so $z-P_M z=E(Az-b)$. The map $E$ is injective and $A$ is surjective onto its row-coordinate space. The squared objective $\|E(y-b)\|^2$ is strictly convex in $y$, so it has one minimizing output $y_r$ on the convex compact image $AB_r$. Consequently
\[
 Z_r=\{z:\ \sigma\cdot z\le r\ \text{for all }\sigma\in\{-1,1\}^n,\ Az=y_r\}.
\]
The identities in the preceding paragraph give $\|y_r-b\|\le\|A\|D_r\le\|A\|\delta_r$. Apply Hoffman's uniform linear error bound for the fixed coefficient system of the displayed inequalities and equalities. The constant is independent of the right-hand side as long as the system is feasible, which here follows from the choice of $y_r$. Every $s\in S$ has inequality violation at most $\delta_r$ on each sign row and equality residual $b-y_r$. Thus for some fixed $C$ depending on $A,n$,
\[
 \sup_{s\in S}\operatorname{dist}(s,Z_r)\le C\delta_r.\tag{1}
\]
This is a lower approximation of *each* point of $S$ by a best-pair fiber, rather than only an upper approximation of that fiber by $S$. It applies also at $r=0$ and $\bar r$.

The set $Z_r$ is exactly the fixed point set of $P_{B_r}P_M$: minimizing the smooth convex function $\frac12\operatorname{dist}(\cdot,M)^2$ over $B_r$ is equivalent to the projection fixed point condition, since its gradient is $z-P_M z$. Equivalently the corresponding $P_M Z_r$ consists of points of $M$ fixed by $P_M P_{B_r}$, the best-approximation pair on the other side. The exact inner iterations converge to fixed points, as already established in the original paper. From a start $z^k$, the projected inner iterates on $M$ are the iterates of $P_M P_{B_{r_{k+1}}}$ starting at $x^k$; their limit is $x^{k+1}$ by continuity. For each $s\in S$, choose $z_s\in Z_{r_{k+1}}$ satisfying (1), and put $x_s=P_M z_s$, so $\|x_s-s\|\le C\delta_{r_{k+1}}$. Nonexpansiveness of the inner composition at this fixed point gives
\[
 \|x^{k+1}-s\|\le \|x^k-s\|+2C\delta_{r_{k+1}}.
\]
The distances $\|x^k-s\|\le\|z^k-s\|\le2\bar r$ hold uniformly in $s$ and $k$. Therefore the original squared quasi-Fejér condition holds with
\[
 \varepsilon_k=8C\bar r\,\delta_{r_{k+1}}+4C^2\delta_{r_{k+1}}^2.
\]
The radius estimate makes this error summable, even geometric.

## Convergence rate for a selected solution

Apply the same Hoffman bound with the right-hand side at $\bar r$, where $Z_{\bar r}=S$. The inequalities for $z^k\in B_{r_k}\subseteq B_{\bar r}$ need no correction and the equality residual has norm at most $\|A\|\delta_{r_k}$. Thus $\operatorname{dist}(z^k,S)\le C'\delta_{r_k}$. Combining with (1) shows $\operatorname{dist}(z^k,Z_{r_{k+1}})\le(C+C')\delta_{r_k}$. Nonexpansiveness of the *entire* inner map and its limit, measured to a nearest fixed point in this layer, implies
\[
 \|z^{k+1}-z^k\|\le 2\operatorname{dist}(z^k,Z_{r_{k+1}})\le 2(C+C')\delta_{r_k}.
\]
This is a geometric finite-length bound. The limit belongs to $S$ by the preceding distance estimate and closedness. The tail of the geometric series gives linear convergence of $z^k$ and of $x^k=P_M z^k$ to this point, with the $\sqrt n=1$ case terminating after the first radius update.

The original §3 estimates the radii, proves convergence when $S$ is a singleton, and explicitly leaves the quasi-Fejér property when $S$ is not a singleton. We reuse alternating projection convergence and the classical [Hoffman 1952 error bound](https://doi.org/10.6028/jres.049.031). The additional step is to apply Hoffman to the best-pair system with its varying output right-hand side; the bound on distance to $S$ alone does not give (1). Exact source, authors, algorithm, Hoffman/Fejér follow-up, and project [BP_MAP](https://github.com/lrsantos11/BP_MAP) searches found no same-scope proof in the checked sources.
