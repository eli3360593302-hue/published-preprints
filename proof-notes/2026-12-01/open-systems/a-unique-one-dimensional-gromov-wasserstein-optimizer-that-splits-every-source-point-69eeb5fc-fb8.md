# A unique one-dimensional Gromov–Wasserstein optimizer that splits every source point

[Research question card](../../../problems/open-systems/a-unique-one-dimensional-gromov-wasserstein-optimizer-that-splits-every-source-point-69eeb5fc-fb8.md)

## Original problem

Does there exist a pair of compactly supported, centered probability measures mu,nu in P(R), with mu absolutely continuous with respect to one-dimensional Lebesgue measure, such that for the squared-distance Gromov--Wasserstein problem min_{pi in Pi(mu,nu)} int_{R x R} int_{R x R} | |x-x'|^2-|y-y'|^2 |^2 d pi(x,y) d pi(x',y'), no optimal coupling pi is induced by a measurable map T:R->R (that is, pi=(id,T)_#mu), while every optimal coupling is supported on the union of two graphs--either the graphs of two measurable maps from R to R, or a graph and an anti-graph (the graph of a measurable map from the target to the source)?

[Section 3.3.1, Adversarial computation of non-monotone optimal correspondence plans](https://arxiv.org/abs/2210.11945v3)

## Result

This gives a centered, symmetric compact target. It is absolutely continuous since each branch $y=\pm\sqrt{x^2-1}$ on each interval has a Lipschitz inverse $x=\pm\sqrt{1+y^2}$ on its image. For smooth densities, replace each uniform component by a symmetric $C^\infty$ probability bump with compact support strictly inside its interval and symmetric about the same midpoint. The proof below then applies unchanged. Each branch of the target pushforward is a smooth diffeomorphism on a neighborhood of the corresponding bump support, so the target also has a $C^\infty$ density.

## Proof and verification

**Original question and scope.** This proves [Dumont–Lacombe–Vialard, Conjecture 3.11](https://arxiv.org/pdf/2210.11945v3#page=21) for the squared-distance Gromov–Wasserstein cost. Both marginals are centered and compactly supported on \(\mathbb R\), and both may have \(C^\infty\) densities. The unique optimizer has two distinct equiprobable target values at almost every source point. It is supported on two forward graphs and is a deterministic map in the reverse direction.

## 1. Marginals and proposed coupling

Put \(I_+=[1,9/8]\), \(I_-=[-101,-100]\), and \(q=17/1625<1/50\). Let \(X_0\) have law \(\mu\), the mixture with weights \(1-q,q\) of the uniform laws on \(I_+,I_-\), respectively. The two component means are \(17/16\) and \(-201/2\), so the mixture has mean zero. Let \(\sigma\) be an independent fair sign and set

$$
Y_0=\sigma\sqrt{X_0^2-1},\quad \nu=\mathcal L(Y_0),\quad
\pi_0=\mathcal L(X_0,Y_0).
$$

This gives a centered, symmetric compact target. It is absolutely continuous since each branch \(y=\pm\sqrt{x^2-1}\) on each interval has a Lipschitz inverse \(x=\pm\sqrt{1+y^2}\) on its image. For smooth densities, replace each uniform component by a symmetric \(C^\infty\) probability bump with compact support strictly inside its interval and symmetric about the same midpoint. The proof below then applies unchanged. Each branch of the target pushforward is a smooth diffeomorphism on a neighborhood of the corresponding bump support, so the target also has a \(C^\infty\) density.

## 2. The magnitude deficit controls the full objective

Let \((X,Y)\) have any law \(\pi\in\Pi(\mu,\nu)\), and let \((X',Y')\) be an independent copy. The squared-distance GW objective is

$$
\mathcal G(\pi)=\mathbb E[((X-X')^2-(Y-Y')^2)^2].
$$

The pure \(X\) and pure \(Y\) fourth-moment terms are fixed by the marginals. Since both variables are centered,

$$
\mathbb E[(X-X')^2(Y-Y')^2]
=2\mathbb E[X^2Y^2]+2\mathbb E[X^2]\mathbb E[Y^2]+4(\mathbb E[XY])^2.
$$

Consequently minimizing \(\mathcal G\) is equivalent to maximizing

$$
J(\pi)=\mathbb E[X^2Y^2]+2(\mathbb E[XY])^2.
$$

Write \(Z=X^2-1\) and \(W=Y^2\). Both have the same marginal law \(\eta\) by construction. At \(\pi_0\), \(Z=W\) and \(\mathbb E[X_0Y_0]=0\). By the shared marginal law, for any \(\pi\)

$$
J(\pi_0)-J(\pi)
=\frac12\mathbb E[(Z-W)^2]-2(\mathbb E[XY])^2.
\tag{1}
$$

The support of \(\eta\) is contained in \(J_+=[0,17/64]\) and \(J_-=[9999,10200]\). The inverse \(F\) of \(x\mapsto x^2-1\) on the source support is \(+\sqrt{1+z}\) on \(J_+\) and \(-\sqrt{1+z}\) on \(J_-\). Thus \(X=F(Z)\). Symmetry of \(\nu\) gives \(\mathbb E[F(W)Y]=0\) for every coupling. We estimate the difference on the same coupling:

$$
|\mathbb E[XY]|^2
=|\mathbb E[(F(Z)-F(W))Y]|^2
\le\mathbb E[(Z-W)^2]\cdot\mathbb E[L(W)^2W],
\tag{2}
$$

where \(L=1/2\) on \(J_+\) and \(L=1/90\) on \(J_-\). Indeed \(|F(z)-F(w)|\le L(w)|z-w|\) for all \(z,w\) in these two intervals. On the same interval this follows from a derivative bound of \(1/2\) on \(J_+\) and \(1/200\) on \(J_-\). On different intervals the numerator is less than 103, while the denominator is greater than 9998, so the ratio is less than \(1/90\). The inequality (2) is then Cauchy–Schwarz.

The coefficient in (2) only depends on the common magnitude marginal and is strictly small:

$$
\mathbb E[L(W)^2W]
\le \frac{17}{256}+\frac{10200q}{90^2}
<\frac{17}{256}+\frac{17}{675}<\frac1{10}.
$$

In particular, (1) is at least \(\frac{3}{10}\mathbb E[(Z-W)^2]\). This positive bound controls the gain from varying the covariance in the original quadratic functional, including couplings far from \(\pi_0\).

## 3. Exact optimizer and its two graphs

Every optimum must have \(W=Z\) almost surely, hence \(X=F(Y^2)\) almost surely. Because the second marginal is fixed, this determines the joint law as \((F((\cdot)^2),\operatorname{id})_\#\nu\), which equals \(\pi_0\). In particular the optimizer is unique. In the forward direction its disintegration is

$$
\pi_0(dy\mid x)=\frac12\delta_{\sqrt{x^2-1}}(dy)
+\frac12\delta_{-\sqrt{x^2-1}}(dy).
$$

The two atoms are distinct for \(\mu\)-almost every \(x\). Thus \(\pi_0\) is not induced by a measurable map from \(\mu\) to \(\nu\), and both forward graphs occur. The reverse-deterministic structure is consistent with the direction of Conjecture 3.11, which imposes absolute continuity on the source and asks if a forward Monge optimizer must exist.

## 4. Exact precedent boundary

The [published article and abstract](https://doi.org/10.1007/s10208-024-09643-0) and [authors' repository](https://github.com/theodumont/monge-gromov-wasserstein) give numerical evidence for the original question. [Beinert–Heiss–Steidl, 2023](https://doi.org/10.1137/22M1497808) exclude both monotone assignments in finite equal-weight instances. Their conclusion allows another permutation and does not establish absence of every measurable Monge optimizer with an absolutely continuous source. The fixed-marginal centered moment reduction is already implicit in the source linearization (3.8). The added step is (2), which keeps the quadratic covariance reward and the magnitude loss on the same candidate coupling, with a strict bound uniform over the whole coupling set. Focused later-paper and public-code searches found no same-scope rigorous construction.
