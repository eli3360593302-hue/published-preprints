# A fixed law with arbitrarily slow empirical Orlicz norm convergence

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/a-fixed-law-with-arbitrarily-slow-empirical-orlicz-norm-convergence-2b409628-fc8.md)

**Independently checked answer**

## Original problem

Fix $\alpha\in[1,2]$ and $\psi_\alpha(t)=\exp(|t|^\alpha)-1$. For a real random variable $X$, set $\|X\|_{\psi_\alpha}=\inf\{\sigma>0:\mathbb E\psi_\alpha(|X|/\sigma)\le1\}$, and, for iid $X_1,\ldots,X_n\sim X$, set $\widehat\sigma_{\psi_\alpha}(X_1,\ldots,X_n)=\inf\{\sigma>0:n^{-1}\sum_{i=1}^n\psi_\alpha(|X_i|/\sigma)\le1\}$. Theorem 3.5 shows that for every $\beta>0$ there is a fixed $X$ with $\|X\|_{\psi_\alpha}=1$ for which $\limsup_{n\to\infty}|\widehat\sigma_{\psi_\alpha}-\|X\|_{\psi_\alpha}|/n^{-\beta}=\infty$ almost surely. Does the same fixed-distribution conclusion hold for every deterministic sequence $r_n>0$ with $r_n\to0$, namely: for every such $r_n$, does there exist a fixed $X$ with $\|X\|_{\psi_\alpha}=1$ such that $\limsup_{n\to\infty}|\widehat\sigma_{\psi_\alpha}(X_1,\ldots,X_n)-\|X\|_{\psi_\alpha}|/r_n=\infty$ almost surely?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 3, Central limit theorem; quote: "Note that Theorem 3.5 does not rule out a potential uniform logarithmic rate of convergence. However, we conjecture that there does not exist any uniform rate of convergence for the empirical Orlicz norm, as the following statistical lower bound holds for any estimator."](https://arxiv.org/abs/2510.25408)

## Result

For every $\alpha\in[1,2]$ and every deterministic positive $r_n\to0$, there is one law $X$, with $\|X\|_{\psi_\alpha}=1$, such that for any i.i.d. sample sequence from that law, $\limsup_n|\widehat\sigma_{\psi_\alpha,n}-1|/r_n=+\infty$ almost surely. The construction works for any nonnegative continuous strictly increasing, unbounded $\psi$ with $\psi(0)=0$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
