# Antichain fibres alone do not force concavity

**Partial progress**

## Original problem

For every strictly increasing integer sequence (a_n) with a_1=2 and every n≥1, is p↦H(P_n(p)) concave on [0,1] for the recursive overlap probability vectors?

P_1(p)=(p,1−p). At each n, embed P_n into the beginning/end of R^{a_{n+1}} by zero padding, and take P_{n+1}=p L(P_n)+(1−p)R(P_n). Use Shannon entropy and the zero-mass convention.

[Jörg Neunhäuserer, Recursive overlap Bernoulli distributions and an entropy concavity conjecture, arXiv:2609.05546v1 Conjecture 3.1.](https://arxiv.org/abs/2609.05546)

## Result

Let $X\in\{0,1\}^n$ have iid Bernoulli($p$) coordinates, $K=|X|$, $D=K-n/2$ and $S=f(X)$ for any fixed map of finite sets. Let $N_s=|f^{-1}(s)|$ for each nonempty fibre. Under the uniform law at $p=1/2$, a single word has probability $w=2^{-n}$, $w'=4Dw$, $w''=(16D^2-4n)w$. Write $W_s$ for the fibre probability. The twice differentiated Shannon entropy is $-\sum_s W_s''\log W_s-\sum_s (W_s')^2/W_s$. Since $W_s=N_s2^{-n}$, $\sum_sW_s''=0$ and $\mathbb ED^2=n/4$, this gives

$$
\frac{H''(1/2)}{16}=-\operatorname{Cov}(D^2,\log N_S)
-\operatorname{Var}(\mathbb E[D\mid S]).
$$

The unresolved midpoint condition is the nonnegativity of the sum on the right before negation, for a single legal linear sum. The original demands the corresponding sign for every $p$.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
