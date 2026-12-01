# Two-period equality characterizes frequency-independence in Kelly betting

[Research question card](../../../problems/open-systems/two-period-equality-characterizes-frequency-independence-in-kelly-betting-f9bad701-ada.md)

## Original problem

In the no-transaction-cost Kelly betting model, let {X(k)}_{k>=0} be i.i.d. returns with support bounds -1 <= X_min < 0 < X_max < infinity and E[X(0)] > 0. For each integer n >= 1, set X_n = product_{k=0}^{n-1}(1+X(k))-1 and, for K in [0,1], set g_n(K)=(1/n)E[log(1+K X_n)] and g_n^*=max_{K in [0,1]} g_n(K). Is the condition g_n^*=g_1^* for every integer n >= 1 sufficient to imply E[1/(1+X(0))] <= 1?

[I. Introduction](https://arxiv.org/abs/1801.06737v2)

## Result

The Hsieh doctoral thesis, [§6.4, Theorem 6.4.1](https://asset.library.wisc.edu/1711.dl/TD2KRX5JSZAGB84/R/file-19c6d.pdf), already uses the held portfolio's conditional fraction to establish $g_n^*\le g_1^*$ and §6.6 proves sufficiency. We use that identity and establish the strict return at its equality case, followed by the uniform deficit using pairs. [Hsieh, arXiv:2004.12099 Theorem 3.2](https://arxiv.org/pdf/2004.12099#page=3) characterizes when an all-in single-asset weight is optimal in the multi-asset problem and thus already supplies the one-period endpoint criterion under its positivity hypotheses. It does not assert the bridge from equal optimal values at different periods to an all-in optimal weight. [Hsieh, arXiv:2103.04898 §§3–4 and Appendix A](https://arxiv.org/pdf/2103.04898) proves asymptotic results under presence of a dominant asset and revisits the high-frequency maximum; those results do not give this equality necessity. The proof here handles zero returns and an infinite inverse moment. It leaves separate the original Conjecture 1 about comparison at adjacent periods $n$ and $n+1$.

## Proof and verification

**Scope.** Hsieh–Barmish–Gubner v2 第 V 节 Conjecture 2 全域。原有界独立同分布收益、允许 \(X=-1\) 和倒数无穷期望、\(\mathbb E X>0\)、无交易费用及 \(K\in[0,1]\)。任意一个 \(n\ge2\) 与逐步重新平衡的最优值相等，已等价于原充分吸引条件。

## Source and claim

[Hsieh, Barmish and Gubner, arXiv:1801.06737v2, §V Conjecture 2, p. 7](https://arxiv.org/pdf/1801.06737v2#page=7) ask whether \(\mathbb E[(1+X)^{-1}]\le1\) is necessary for \(g_n^*=g_1^*\) for all \(n\ge1\). Take the reciprocal at \(X=-1\) to be \(+\infty\), and \(\log 0=-\infty\).

Let \(Y_i=1+X_i\) denote the i.i.d. bounded nonnegative gross returns and \(P_n=\prod_{i=1}^nY_i\). The source's no-cost buy-and-hold growth is
$$
g_n(K)=\frac1n\mathbb E\log(1-K+KP_n),\qquad
g_n^*=\max_{0\le K\le1}g_n(K).
$$
Under \(\mathbb E Y_1>1\), the following are equivalent:

- \(\mathbb E Y_1^{-1}\le1\).
- \(g_2^*=g_1^*\).
- \(g_n^*=g_1^*\) for some integer \(n\ge2\).
- \(g_n^*=g_1^*\) for every integer \(n\ge1\).

Moreover if \(g_2^*<g_1^*\), then for every \(n\ge2\),
$$
g_1^*-g_n^*\ge
\frac{2\lfloor n/2\rfloor}{n}(g_1^*-g_2^*)\ge
\frac23(g_1^*-g_2^*)>0.
$$

## Proof

For every fixed \(n\), the log in the definition is bounded above uniformly in \(K\) because the gross returns are bounded. Reverse Fatou makes \(g_n\) upper semicontinuous on the full compact interval, with the extended value allowed at \(1\), so the maximum is attained. For \(K<1\) its logarithm is bounded below by \(\log(1-K)\).

On \([0,1)\) the derivative is
$$
g_1'(K)=\mathbb E\frac{Y_1-1}{1+K(Y_1-1)}.
$$
At zero it is strictly positive. The contribution from \(Y_1\ge1\) is uniformly bounded, and on \(Y_1<1\) the absolute value of the integrand increases as \(K\uparrow1\). It follows that the limit as \(K\uparrow1\) is \(1-\mathbb E[Y_1^{-1}]\) in the extended sense. When \(\mathbb E[Y_1^{-1}]>1\), the derivative is negative sufficiently close to \(1\). The function is continuous at \(1\) in the extended sense, by bounded convergence on \(Y_1\ge1\) and monotone convergence of minus the logarithm on \(Y_1<1\). Hence an optimum is attained in \((0,1)\). It is unique because \(\Pr(Y_1\ne1)>0\) makes the expected logarithm strictly concave where it is finite. Write \(K_\star\in(0,1)\) for that optimum.

For \(K<1\), the true stock fraction after the first return and before the second return is
$$
A_K(Y_1)=\frac{K Y_1}{1-K+K Y_1}.
$$
The same buy-and-hold wealth factors pathwise as
$$
1-K+K Y_1Y_2=(1-K+K Y_1)\bigl(1-A_K(Y_1)+A_K(Y_1)Y_2\bigr).
$$
Independence gives \(2g_2(K)=g_1(K)+\mathbb E\,g_1(A_K(Y_1))\). Both terms are bounded above by \(g_1^*\). For \(K\ne K_\star\), the first term is strictly below. For \(K=K_\star\), the equation \(A_K(y)=K_\star\) holds exactly when \(y=1\), so the second term is strictly below. At \(K=1\), \(g_2(1)=g_1(1)<g_1^*\) with extended values, including a positive chance of \(Y_1=0\) or a divergent negative log moment. Thus every \(K\) has \(g_2(K)<g_1^*\), and attainment of the maximum implies \(g_2^*<g_1^*\).

Group a length \(n\) buy-and-hold trajectory into consecutive pairs and possibly one last period. For \(K<1\) the cash position guarantees positive wealth at every intermediate step. The current stock fraction is a measurable function of past returns, is in \([0,1)\), and is independent of the next block. Its next block conditional mean log increment is at most \(2g_2^*\) for a pair or \(g_1^*\) for the singleton. One can sum the conditional expectations because each increment is absolutely integrable for fixed \(n,K<1\), by the deterministic lower cash position \(1-K\) and upper bound from the bounded returns. This proves \(ng_n(K)\le 2\lfloor n/2\rfloor g_2^*+(n\bmod 2)g_1^*\). For \(K=1\), either the value is \(-\infty\), or \(g_n(1)=g_2(1)=g_1(1)\) by logarithmic additivity, so the same bound holds. Optimizing yields the stated gap. In particular no \(n\ge2\) can match \(n=1\) if \(\mathbb E[Y_1^{-1}]>1\).

Conversely, if \(\mathbb E[Y_1^{-1}]\le1\), then \(Y_1>0\) almost surely, \(\mathbb E|\log Y_1|<\infty\), and \(\mathbb E[P_n^{-1}]=(\mathbb E[Y_1^{-1}])^n\le1\). The inequality \(\log u\le u-1\) gives
$$
n(g_n(K)-g_n(1))
=\mathbb E\log\bigl(K+(1-K)P_n^{-1}\bigr)
\le(1-K)(\mathbb E P_n^{-1}-1)\le0.
$$
Thus \(K=1\) attains the optimum and \(g_n^*=g_n(1)=\mathbb E\log Y_1\) for all \(n\), recovering the source's sufficiency.

## Prior and reuse

The Hsieh doctoral thesis, [§6.4, Theorem 6.4.1](https://asset.library.wisc.edu/1711.dl/TD2KRX5JSZAGB84/R/file-19c6d.pdf), already uses the held portfolio's conditional fraction to establish \(g_n^*\le g_1^*\) and §6.6 proves sufficiency. We use that identity and establish the strict return at its equality case, followed by the uniform deficit using pairs. [Hsieh, arXiv:2004.12099 Theorem 3.2](https://arxiv.org/pdf/2004.12099#page=3) characterizes when an all-in single-asset weight is optimal in the multi-asset problem and thus already supplies the one-period endpoint criterion under its positivity hypotheses. It does not assert the bridge from equal optimal values at different periods to an all-in optimal weight. [Hsieh, arXiv:2103.04898 §§3–4 and Appendix A](https://arxiv.org/pdf/2103.04898) proves asymptotic results under presence of a dominant asset and revisits the high-frequency maximum; those results do not give this equality necessity. The proof here handles zero returns and an infinite inverse moment. It leaves separate the original Conjecture 1 about comparison at adjacent periods \(n\) and \(n+1\).
