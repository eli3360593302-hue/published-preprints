# A fixed law with arbitrarily slow empirical Orlicz norm convergence

[Research question card](../../../problems/graphs-and-geometry/a-fixed-law-with-arbitrarily-slow-empirical-orlicz-norm-convergence-2b409628-fc8.md)

## Original problem

Fix $\alpha\in[1,2]$ and $\psi_\alpha(t)=\exp(|t|^\alpha)-1$. For a real random variable $X$, set $\|X\|_{\psi_\alpha}=\inf\{\sigma>0:\mathbb E\psi_\alpha(|X|/\sigma)\le1\}$, and, for iid $X_1,\ldots,X_n\sim X$, set $\widehat\sigma_{\psi_\alpha}(X_1,\ldots,X_n)=\inf\{\sigma>0:n^{-1}\sum_{i=1}^n\psi_\alpha(|X_i|/\sigma)\le1\}$. Theorem 3.5 shows that for every $\beta>0$ there is a fixed $X$ with $\|X\|_{\psi_\alpha}=1$ for which $\limsup_{n\to\infty}|\widehat\sigma_{\psi_\alpha}-\|X\|_{\psi_\alpha}|/n^{-\beta}=\infty$ almost surely. Does the same fixed-distribution conclusion hold for every deterministic sequence $r_n>0$ with $r_n\to0$, namely: for every such $r_n$, does there exist a fixed $X$ with $\|X\|_{\psi_\alpha}=1$ such that $\limsup_{n\to\infty}|\widehat\sigma_{\psi_\alpha}(X_1,\ldots,X_n)-\|X\|_{\psi_\alpha}|/r_n=\infty$ almost surely?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 3, Central limit theorem; quote: "Note that Theorem 3.5 does not rule out a potential uniform logarithmic rate of convergence. However, we conjecture that there does not exist any uniform rate of convergence for the empirical Orlicz norm, as the following statistical lower bound holds for any estimator."](https://arxiv.org/abs/2510.25408)

## Result

For every $\alpha\in[1,2]$ and every deterministic positive $r_n\to0$, there is one law $X$, with $\|X\|_{\psi_\alpha}=1$, such that for any i.i.d. sample sequence from that law, $\limsup_n|\widehat\sigma_{\psi_\alpha,n}-1|/r_n=+\infty$ almost surely. The construction works for any nonnegative continuous strictly increasing, unbounded $\psi$ with $\psi(0)=0$.

## Proof and verification

**Scope.** For every \(\alpha\in[1,2]\) and every deterministic positive \(r_n\to0\), there is one law \(X\), with \(\|X\|_{\psi_\alpha}=1\), such that for any i.i.d. sample sequence from that law, \(\limsup_n|\widehat\sigma_{\psi_\alpha,n}-1|/r_n=+\infty\) almost surely. The construction works for any nonnegative continuous strictly increasing, unbounded \(\psi\) with \(\psi(0)=0\).

## Source and first test

[Mies, Statistics & Probability Letters 235 (2026) 110734, §3, p. 4, conjecture between Theorems 8 and 9](https://repository.tudelft.nl/file/File_ebf443b5-32c5-4618-8a9a-ab9daa6bb381#page=5), and [arXiv:2510.25408v2, §3 after Theorem 3.5](https://arxiv.org/html/2510.25408v2#S3). The fixed-law quantifier is essential: the sample sizes can depend on the proposed rate and the previous construction, but the final law must be chosen once and work on a single infinite i.i.d. sample. The first test is to reserve an exact amount of Orlicz moment in each tail atom and choose that atom after setting the sample size at which it should remain unseen.

## Construction and proof

Write \(w_j=2^{-j}\) and let \(n_0=0\). Recursively choose strictly increasing positive atom locations \(x_j\), probabilities \(p_j\), and sample times \(n_j\). For all atoms take \(p_j=w_j/\psi(x_j)\).

At stage \(j\), the atoms with index below \(j\) are fixed. At scale 1 they have total Orlicz moment \(\sum_{i<j}w_i=1-2w_j\). Choose a fixed \(\delta_j\in(0,1/2)\) sufficiently small that
\[
 \sum_{i<j} p_i\psi\!\left(\frac{x_i}{1-\delta_j}\right)\le 1-w_j.
\]
This is possible by continuity of the finite sum. For \(j=1\) the sum is zero. Set \(M_j=\max_{i<j}\psi(x_i/(1-\delta_j))\), taking \(M_1=0\).

Choose \(n_j>\max(n_{j-1},1)\) so large that \(r_{n_j}<\delta_j/j\) and \(M_j^2/(n_j w_j^2)\le 2^{-j}\). Then choose \(x_j\) larger than all previously chosen locations with \(\psi(x_j)\ge 2 n_j\). Thus \(p_j\le w_j/(2n_j)\). The future choices preserve these conditions. Define the law to take value \(x_j\) with probability \(p_j\) and value zero with all remaining mass, which is positive because \(\sum_j p_j\le\sum_j w_j/2=1/2\). It may equally be symmetrized without changing any absolute-value statistic below.

Since the Orlicz moment at scale 1 is \(\sum_jw_j=1\), this scale is feasible. At every smaller positive scale each summand is at least its contribution at scale 1, and the first summand is strictly larger. Thus the population Orlicz norm is exactly 1.

For the resulting fixed law and any i.i.d. sample, the probability that an atom \(x_i\) with \(i\ge j\) occurs among the first \(n_j\) observations is at most
\[
 n_j \sum_{i\ge j}p_i \le \frac12\sum_{i\ge j}w_i=2^{-j}.
\]
Here \(n_i\ge n_j\), even though those atoms were chosen at later stages. For the same \(n_j\) observations define \(Z_{j,\ell}\) to be \(\psi(X_\ell/(1-\delta_j))\) if \(X_\ell\) is one of the atoms \(x_i\) with \(i<j\), and zero otherwise. These variables are i.i.d. for fixed \(j\), bounded by \(M_j\), and have mean at most \(1-w_j\). Thus Chebyshev bounds the probability that their empirical mean is greater than 1 by \(M_j^2/(n_jw_j^2)\le 2^{-j}\).

The sum of the two exceptional probabilities is finite. The first Borel–Cantelli lemma implies that almost surely, for all sufficiently large \(j\), no atom of index at least \(j\) has been sampled by \(n_j\), and the empirical moment of the actually observed sample at \(1-\delta_j\) is at most 1. The empirical Orlicz norm is then at most \(1-\delta_j\) by its defining infimum. This yields almost surely
\[
 \frac{|\widehat\sigma_{\psi,n_j}-1|}{r_{n_j}}\ge \frac{\delta_j}{r_{n_j}}>j
\]
for all large \(j\). This is the requested fixed-distribution conclusion for the full arbitrary deterministic rate.

## Prior and scope

The journal's Theorem 8, and arXiv v2 Theorem 3.5, consider a fixed law only for polynomial benchmarks via a Pareto-transformed model. The journal's Theorem 9, and arXiv v2 Theorem 3.6, permit arbitrary rates with a different law at each sample size. The paragraph after Theorem 9 specifically distinguishes these scopes. The diagonal construction above gives a single fixed law for an arbitrary specified rate. [Estimation of the sub-Gaussian Parameter, arXiv:2606.06384](https://arxiv.org/abs/2606.06384), introduction and its discussion of Mies, concerns the different, centered mgf parameter. The exact journal proof, the author's page, arXiv and indexed searches in MathDB, clawrXiv, Hexagon, GitHub and Lean were checked. No separate original-scale fixed-law, arbitrary-rate result was identified. Independent review is pending.
