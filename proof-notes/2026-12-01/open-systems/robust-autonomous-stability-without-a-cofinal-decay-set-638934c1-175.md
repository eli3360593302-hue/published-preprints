# Robust autonomous stability without a cofinal decay set

[Research question card](../../../problems/open-systems/robust-autonomous-stability-without-a-cofinal-decay-set-638934c1-175.md)

## Original problem

Does uniform global asymptotic stability of Σ(Γ), or even existence of ρ in K∞ with Σ(Γρ) UGAS, force the decay set Ψ(Γ)={s:Γ(s)≤s} to be cofinal in the componentwise order of the given positive cone?

Generalized gain operator in the source. The stronger witness may be ordinary, locally finite, with all predecessor sets nonempty. Cofinality asks a supersolution for every bounded target.

[Section 6 item 2 final sentence; same question with enlargement in preceding arXiv versions. Defs.2.1-2.2 and §2.1 define gain and cofinality.](https://arxiv.org/html/2503.03925v7#S6)

## Result

[Christoph Kawan, arXiv:2503.03925v7, §6 item 2, final sentence](https://arxiv.org/html/2503.03925v7#S6). Uniform global asymptotic stability of $\Sigma(\Gamma)$ does not imply that the decay set $\Psi(\Gamma)=\{s:\Gamma(s)\le s\}$ is cofinal. The example is an ordinary gain operator with every indegree in $\{1,2\}$, no self-loops, and UGAS even for the enlargement $\Gamma_\rho=(\mathrm{id}+\rho)\circ\Gamma$ for some $\rho\in\mathcal K_\infty$.

## Proof and verification

**Scope.** [Christoph Kawan, arXiv:2503.03925v7, §6 item 2, final sentence](https://arxiv.org/html/2503.03925v7#S6). Uniform global asymptotic stability of $\Sigma(\Gamma)$ does not imply that the decay set $\Psi(\Gamma)=\{s:\Gamma(s)\le s\}$ is cofinal. The example is an ordinary gain operator with every indegree in $\{1,2\}$, no self-loops, and UGAS even for the enlargement $\Gamma_\rho=(\mathrm{id}+\rho)\circ\Gamma$ for some $\rho\in\mathcal K_\infty$.

## Ordinary gain operator

Let the index set consist of countably many disjoint identical blocks with four coordinates $(x,w,u,v)$. On nonnegative reals put
$$
d(t)=\sqrt{1+t}-1,\qquad h(t)=t-d(t),\qquad
F(x,p)=\max\{2\min(x,1)p,\max(x,p)/4\}.
$$
The block map is
$$
\Gamma(x,w,u,v)=\bigl(h(w),h(x),F(x,v),F(x,u)\bigr).
$$
The first two coordinates are the control pair. They depend only on each other, and the last two also receive $x$. All genuine edges can carry the identity interconnection gains. The aggregation function for a control receiver is $z\mapsto h(\|z\|_\infty)$; it yields the asserted formula on its single predecessor coordinate. On an active receiver use
$$
z\mapsto\max\{2\min(z_x,1)z_p,\|z\|_\infty/4\}
$$
with $p$ the opposite active coordinate. These functions are monotone, vanish at zero, and are uniformly bounded below by $\|z\|_\infty/4$ because $d(t)\le t/2$ and $h(t)\ge t/2$. They satisfy finite continuity and equicontinuity on bounded sets: $h$ is $1$-Lipschitz, and the product term has Lipschitz constant at most $2(1+R)$ on each sup norm ball of radius $R$. This verifies Definition 2.1. The bound $\|\Gamma(s)\|_\infty\le2\|s\|_\infty$ and coordinatewise continuity of the finitely many inputs per coordinate also verify sequential weak-star continuity, since bounded coordinatewise convergence in $\ell^\infty$ is weak-star convergence.

## Uniform global stability after enlargement

Take $\rho(t)=d(t)/2$, which belongs to $\mathcal K_\infty$. The enlarged control law
$$
g(t)=h(t)+\rho(h(t))\le t-\tfrac12 d(t)
$$
is increasing and at most $t$. Let $r_n$ be the supremum of all control coordinates of the enlarged dynamics. Then $r_{n+1}=g(r_n)$, since applying an increasing continuous $g$ and exchanging the coordinates preserves this supremum. While $r_n>1/4$, it decreases by at least $\eta=d(1/4)/2>0$. For any initial state of norm $R$, by some integer $m\le R/\eta+1$ one has $r_m\le1/4$.

For $t\in[0,1/4]$, the identity $d(t)=t/(\sqrt{1+t}+1)$ gives $d(t)\ge 2t/5$, and hence $g(t)\le(4/5)t$. For $x\le1/4$, the active output satisfies $F(x,p)\le\max(x,p)/2$. Everywhere, $F(x,p)\le 2\max(x,p)$ and $\rho(t)\le t/4$. Thus an enlarged step multiplies the full norm by at most $5/2$, and once all controls lie below $1/4$, by at most $q=4/5$. With $a=5/2$, for integer $n\ge0$ this yields
$$
\|\Gamma_\rho^n(s)\|_\infty
\le R\,a^{\min(n,m)} q^{(n-m)_+}
\le R\,(a/q)^{R/\eta+1}q^n.
$$
The last expression defines a $\mathcal K\mathcal L$ function of $(R,n)$, with the same formula for real time. Therefore $\Sigma(\Gamma_\rho)$ is UGAS. Monotonicity and $\Gamma\le\Gamma_\rho$ give the same bound for $\Sigma(\Gamma)$.

## A target with no dominating decay point

Let the target in the first block be $(1,0,1,1)$, and zero in all other blocks. If a decay point dominated this target, its first block would have $x,u,v\ge1$. But then the two active outputs satisfy
$$
(\Gamma(s))_u\ge 2v,\qquad (\Gamma(s))_v\ge 2u.
$$
The decay inequalities would require both $u\ge 2v$ and $v\ge2u$, impossible for positive $u,v$. Thus $\Psi(\Gamma)$ is not cofinal. A single finite block is already a counterexample.

## Relation to the neighboring question and prior results

The separate maximum monotone bounded invertibility question, used a three-coordinate exchange with gain $\min(x,1)$ and immediate clearing of $x$. Its base decay set is cofinal: above any bounded target one can keep every $x$ and raise the active coordinates in each block to a common value at least as large as the full target norm. Reused here is the separation of the autonomous gate dynamics from the active exchange. The cofinality obstruction requires the new activated gain $2$ and the two incompatible decay inequalities. The extra control coordinate and the slower unaided decay pay for nonempty predecessor sets and a nontrivial enlargement.

The exact-source and cofinality searches located Kawan's own [earlier v5 discussion](https://arxiv.org/html/2503.03925v5) and the results for restricted operator or graph classes. The all-nonempty ordinary operator above is outside the homogeneous-subadditive and max-type classes and the irreducible finite-network conditions. Since $h(t)/t\to 1$ as $t\to\infty$, the ratio $h^k(t)/t$ tends to 1 for every fixed $k$. The autonomous system here has no global estimate of the form $R\gamma(n)$ with $\gamma(n)\to0$.
