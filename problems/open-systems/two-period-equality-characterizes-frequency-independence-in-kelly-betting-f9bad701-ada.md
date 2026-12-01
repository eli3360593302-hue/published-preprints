# Two-period equality characterizes frequency-independence in Kelly betting

[Read the full proof](../../proof-notes/2026-12-01/open-systems/two-period-equality-characterizes-frequency-independence-in-kelly-betting-f9bad701-ada.md)

**Independently checked answer**

## Original problem

In the no-transaction-cost Kelly betting model, let {X(k)}_{k>=0} be i.i.d. returns with support bounds -1 <= X_min < 0 < X_max < infinity and E[X(0)] > 0. For each integer n >= 1, set X_n = product_{k=0}^{n-1}(1+X(k))-1 and, for K in [0,1], set g_n(K)=(1/n)E[log(1+K X_n)] and g_n^*=max_{K in [0,1]} g_n(K). Is the condition g_n^*=g_1^* for every integer n >= 1 sufficient to imply E[1/(1+X(0))] <= 1?

[I. Introduction](https://arxiv.org/abs/1801.06737v2)

## Result

The Hsieh doctoral thesis, [§6.4, Theorem 6.4.1](https://asset.library.wisc.edu/1711.dl/TD2KRX5JSZAGB84/R/file-19c6d.pdf), already uses the held portfolio's conditional fraction to establish $g_n^*\le g_1^*$ and §6.6 proves sufficiency. We use that identity and establish the strict return at its equality case, followed by the uniform deficit using pairs. [Hsieh, arXiv:2004.12099 Theorem 3.2](https://arxiv.org/pdf/2004.12099#page=3) characterizes when an all-in single-asset weight is optimal in the multi-asset problem and thus already supplies the one-period endpoint criterion under its positivity hypotheses. It does not assert the bridge from equal optimal values at different periods to an all-in optimal weight. [Hsieh, arXiv:2103.04898 §§3–4 and Appendix A](https://arxiv.org/pdf/2103.04898) proves asymptotic results under presence of a dominant asset and revisits the high-frequency maximum; those results do not give this equality necessity. The proof here handles zero returns and an infinite inverse moment. It leaves separate the original Conjecture 1 about comparison at adjacent periods $n$ and $n+1$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
