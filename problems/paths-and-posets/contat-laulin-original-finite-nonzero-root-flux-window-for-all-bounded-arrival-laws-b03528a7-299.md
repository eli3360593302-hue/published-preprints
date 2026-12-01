# Contat–Laulin original finite nonzero root flux window for all bounded arrival laws

**Independently checked answer**

## Original problem 1

Within the original bounded-support small-density families of Theorem 3, determine the regime in which the outgoing-root flux on the original deterministic-size random recursive tree has a finite nonzero limit. Give the correct scale (or stronger profile) for general families, paying the cases where the leading power beta_* is achieved only by unit arrivals as well.

Original recursive tree growth with i.i.d. arrivals, alpha→0, mean alpha, stochastic monotonicity, support in {0,...,K} for fixed K and nonzero probability of an arrival size >=2 at each alpha>0; retain original pointwise small-alpha powers. Nonzero flux means not identically zero; an actual nondegenerate bounded-scale law is a satisfactory stronger return. Use deterministic n original tree, not only a Yule-time geometric mixture.

[Contat–Laulin, Bernoulli accepted manuscript, p. 5, second question in the first Extensions paragraph](https://www.e-publications.org/ims/submission/BEJ/user/submissionFile/68526?confirm=de342d85)

## Original problem 2

For binary 0-or-2 car arrivals with mean α, determine the fluctuations of log log θ(μ_α^bin,C) as α↓0, in particular whether a central-limit law exists and its correct centering and normalization, for each fixed C>0.

Uniform recursive trees grow by attaching each new vertex to a uniformly selected earlier vertex. Assign i.i.d. arrivals μ=(1−α/2)δ₀+(α/2)δ₂ per vertex in the coupled tree. Cars move only toward root when their arrival space is occupied. θ is the first tree size with outgoing root flux at least C.

[Contat–Laulin, Bernoulli accepted manuscript, p. 4, immediately after Corollary 1](https://www.e-publications.org/ims/submission/BEJ/user/submissionFile/68526?confirm=de342d85)

## Result

### The finite nonzero root-flux window for bounded arrivals on a random recursive tree

Let $p_j=p_j(\alpha)$ be the arrival probabilities, $a=p_0$, $M(z)=\sum_{j=0}^K p_jz^j$. Assume $\sum jp_j=\alpha\downarrow0$ and $\sum_{j\ge2}p_j>0$; the proof uses neither the individual power laws nor stochastic order between different densities. Write

$$
\frac1{M(z)}=\sum_{j\ge0}c_j z^j,\quad
g(x)=\sum_{j\ge0} c_j\frac{x^j}{j!}.
$$

Let $L=L_\alpha$ be the first positive zero of $g$, $D=D_\alpha=-g'(L)$, and set

$$
b_\alpha=L_\alpha-\log D_\alpha.
\tag{1}
$$

We prove existence, $D>0$, and $b_\alpha\to\infty$. Define $Y_d$ for integers $d\ge1$ by its Laplace transform

$$
\mathbb E e^{-sY_d}=[1+W_0(s/e)]^{-d},\quad s\ge0.
\tag{2}
$$

For all sequences of original deterministic sizes $n=n(\alpha)$, if $\log n-b_\alpha\to x\in\mathbb R$, the original outgoing flux converges in law to a finite integer-valued variable with tails

$$
\Pr(\Phi_x\ge k)=\Pr(Y_{k+1}\le e^x),\qquad k=1,2,\ldots .
\tag{3}
$$

If $\log n-b_\alpha\to-\infty$, it converges to zero in probability; if $\log n-b_\alpha\to+\infty$, it diverges in probability. These are the only regimes with a limit in distribution on the extended nonnegative integers. In particular a finite and not identically zero limiting law occurs exactly when $\log n-b_\alpha$ converges in $\mathbb R$. The limiting flux has strictly positive probability of zero and of each fixed positive integer, for any finite $x$.

Evidence · Proof checked independently within the stated scope.

### The first positive fixed-flux threshold in binary parking on a random recursive tree

Inverting $w e^w=z$ at $z=0$ gives $W_0(z)=z-z^2+3z^3/2+O(z^4)$. Differentiating the Laplace transform for $s>0$ and taking $s\downarrow0$ by monotone convergence identifies the first three moments from this analytic expansion:

$$
\mathbb E Y_d=d/e,\qquad
\mathbb E Y_d^2=d(d+3)/e^2,\qquad
\mathbb E Y_d^3=d(d^2+9d+17)/e^3.
$$

The variance is $3d/e^2>0$. If its logarithm were Gaussian, the lognormal moment identity would require $\mathbb E Y_d^3=(\mathbb E Y_d^2/\mathbb E Y_d)^3=(d+3)^3/e^3$. The two cubic numerators differ by $10d+27>0$. Thus the centered, correctly scaled log-log limit is non-Gaussian. The convergence-of-types theorem also precludes a nondegenerate Gaussian limit under any other deterministic affine normalizations of the same log-log variable.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
