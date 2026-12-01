# The two-sample conditional e-value beats the product mixture for Gaussian scale and geometric families

[Research question card](../../../problems/open-systems/the-two-sample-conditional-e-value-beats-the-product-mixture-for-gaussian-scale-and-geom-9d7ba257-198.md)

## Original problem

For k=2, fix a simple alternative P_(theta_1) x P_(theta_2) from one of the following one-parameter families, with theta_1 and theta_2 ranging over its full parameter space: (i) beta distributions Beta(alpha,beta) with fixed alpha>0 and beta>0 free; (ii) the geometric family; or (iii) Gaussian distributions N(m,v) with fixed m in R and free v>0. Under the null, X_1,X_2 are iid from an arbitrary common member P_(theta_0) of that same family. Define S_mix = p_(theta_1,theta_2)(X_1,X_2)/[product over j=1,2 of ((p_(theta_1)(X_j)+p_(theta_2)(X_j))/2)], and, with Z=X_1+X_2, define S_cond = p_(theta_1,theta_2)(X_1|Z)/p_(theta_0,theta_0)(X_1|Z), whose denominator is independent of theta_0. For e-variables S and T, write S succeeds T when E_(P_(theta_1)xP_(theta_2))[log S] >= E_(P_(theta_1)xP_(theta_2))[log T] for every (theta_1,theta_2), with strict inequality for at least one pair. Prove or disprove that S_mix succeeds S_cond for the beta and fixed-mean/free-variance Gaussian families, while S_cond succeeds S_mix for the geometric family.

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 4, Growth Rate Comparison for Specific Exponential Families; quote: "The ranks that are written in black are proven in Appendix D, while the ranks in blue are merely conjectures based on our simulations as stated above. The results of the simulations on which these conjectures are based are given in Figure 1."](https://arxiv.org/abs/2303.00471)

## Result

Original Hao, Grünwald, Lardy, Long and Adams, *E-values for k-Sample Tests With Exponential Families*, arXiv:2303.00471v2 §4, Sankhya A 86 (2024) 596–636, formally typeset at <https://doi.org/10.1007/s13171-024-00339-9>, Table 1 and Fig. 1 with its discussion. The blue entries compare the product-mixture e-value $S_{\rm mix}=S_{\rm GRO(iid)}$ to $S_{\rm cond}$. The Gaussian scale ordering reverses at every unequal pair, the geometric ordering is true, and the fixed-alpha Beta ordering fails at every choice of alpha for a sufficiently separated pair.

## Proof and verification

Original Hao, Grünwald, Lardy, Long and Adams, *E-values for k-Sample Tests With Exponential Families*, arXiv:2303.00471v2 §4, Sankhya A 86 (2024) 596–636, formally typeset at <https://doi.org/10.1007/s13171-024-00339-9>, Table 1 and Fig. 1 with its discussion. The blue entries compare the product-mixture e-value \(S_{\rm mix}=S_{\rm GRO(iid)}\) to \(S_{\rm cond}\). The Gaussian scale ordering reverses at every unequal pair, the geometric ordering is true, and the fixed-alpha Beta ordering fails at every choice of alpha for a sufficiently separated pair.

**Scope.** 原题 \(k=2\)，任意共同固定 Gaussian 均值和任意正方差、几何分布的全非退化参数域、以及任意固定 \(\alpha>0\) 的 Beta\((\alpha,\beta)\)。比较量是原备择下的期望对数 e 值。三项按一原题登记。

## Exact relative-entropy comparison

Work in the paper's natural statistic: a squared centered Gaussian observation for fixed mean and free variance, the geometric count, and \(Y=-\log(1-X)\) for the fixed-alpha Beta. The transformation for Beta is invertible, and the discarded Gaussian sign is a common independent fair sign under all the laws, so these transformations preserve the growth rates. In each case \(Z=Y_1+Y_2\) is the sum of the natural statistics. Let \(P=P_1\otimes P_2\), \(M=(P_1+P_2)/2\), and \(Q\) be any single null law of the statistic. Subscripts \(Z\) denote pushforward. From the likelihood ratios and the KL chain rule,
\[
\begin{aligned}
G_{\rm mix}&=D(P_1\|M)+D(P_2\|M),\\
G_{\rm cond}&=D(P\|Q^{\otimes2})-D(P_Z\|Q^{\otimes2}_Z),\\
G_{\rm cond}-G_{\rm mix}&=2D(M\|Q)-D(P_Z\|Q^{\otimes2}_Z).
\end{aligned}
\]
In particular \(G_{\rm mix}\le 2\log 2\) because its two density ratios are each at most 2.

Here is a sufficient criterion for strict positive difference. Suppose the two input laws are distinctly ordered stochastically and \(g(z)=\log(dP_Z/dQ^{\otimes2}_Z)(z)\) is strictly convex in \(z\). Put \(R_Z=(M\otimes M)_Z\). Couple \(A_1\le A_2\) by quantile, with laws \(P_1,P_2\) after relabelling. Independently make a second copy \(B_1\le B_2\). The mixed differences of \(g\) give
\[
g(A_1+B_1)+g(A_2+B_2)
\ \ge\
g(A_1+B_2)+g(A_2+B_1),
\]
strict on the positive-probability event that both sorted pairs have strict inequalities. After taking expectations this says \(\mathbb E_{R_Z}g>\mathbb E_{P_Z}g\). In fact the same weak comparison holds for all convex functions whose expectations exist. Data processing and the variational KL lower bound at \(g\) imply
\[
2D(M\|Q)\ \ge\ D(R_Z\|Q^{\otimes2}_Z)\
\ge\ \mathbb E_{R_Z}g-\log\mathbb E_{Q^{\otimes2}_Z}e^g
=\mathbb E_{R_Z}g
>D(P_Z\|Q^{\otimes2}_Z).
\]
The variational step is also \(D(R_Z\|Q^{\otimes2}_Z)-\mathbb E_{R_Z}g=D(R_Z\|P_Z)\ge0\) when all terms are finite. For the two applications below the logarithm \(g\) is at most affine in absolute size on the support, by its explicit integral representation over a bounded interval. Thus the expectations in the criterion exist.

## Geometric comparisons

Parameterize a nonnegative geometric count by \(p_r(j)=(1-r)r^j\), \(0<r<1\). The law is stochastically increasing in \(r\); counting from 1 instead of 0 just shifts \(Z\). For \(r_1>r_2\), the alternative sum mass at \(z\) is
\[
 (1-r_1)(1-r_2)\sum_{j=0}^z r_1^j r_2^{z-j},\qquad z=0,1,\ldots.
\]
The null \(p_q\otimes p_q\) has sum mass \((1-q)^2(z+1)q^z\). Let \(d=(\log r_1-\log r_2)/2>0\). Summing the geometric series shows that \(g(z)\) is an affine function of \(z\) plus
\[
 \log\frac{\sinh((z+1)d)}{(z+1)d}
 =\log\left(\tfrac12\int_{-1}^{1}\exp((z+1)d u)\,du\right).
\]
This is strictly convex since its second derivative is \(d^2\) times the strictly positive variance of \(u\) under the exponentially tilted uniform law. The criterion gives \(G_{\rm cond}>G_{\rm mix}\) for every unequal pair, with equality for coincident parameters. This proves the geometric blue ordering.

## Gaussian scale comparison

With any common fixed mean, \(Y=(X-m)^2\) is gamma with shape \(b=1/2\) and rate \(\lambda=1/(2v)\). These are strictly ordered stochastically by the scale. Under a common-null gamma rate \(\lambda_0\), \(F=Y_1/Z\) is independent of \(Z\) with law \(\mathrm{Beta}(b,b)\); the factorization follows directly from \(Y_1=ZF,\ Y_2=Z(1-F)\) and Jacobian \(Z\). The conditional expectation of the joint alternative-to-null likelihood ratio gives
\[
 g(z)=\mathrm{constant}+(\lambda_0-\lambda_2)z
       +\log\mathbb E[\exp((\lambda_2-\lambda_1)zF)].
\]
The last term is strictly convex when the rates differ, by the same tilted-variance formula. Consequently \(G_{\rm cond}>G_{\rm mix}\) for every unequal pair, the strict reverse of the claimed Gaussian scale rank. As a direct witness, one may take variances \(1,2^{-14}\): under the alternative the event \(|X_2-m|\le2^{-7}|X_1-m|\) has probability \(1/2\), while under the null its conditional probability at every radius is \(q=2\arctan(2^{-7})/\pi<2^{-7}\). Expected conditional KL is at least the Bernoulli divergence \(d(1/2\|q)\ge\tfrac12\log(1/(4q))>\log4\), whereas \(G_{\rm mix}\le\log4\).

## All fixed-alpha Beta families admit a reversal

For fixed \(\alpha>0\), the transformed law of \(Y=-\log(1-X)\) under \(X\sim\mathrm{Beta}(\alpha,\beta)\) has density
\[
 \frac{h(y)e^{-\beta y}}{B(\alpha,\beta)},\qquad
 h(y)=(1-e^{-y})^{\alpha-1},\quad y>0 .
\]
For any common \(\beta_0\), the conditional null density of \(Y_2=t\) given \(Z=z\) is proportional to \(h(t)h(z-t)\) on \(0<t<z\), independent of \(\beta_0\). For \(z\in[1,3]\) and \(0<\delta<1/2\), its probability of \(Y_2\le\delta\) is at most \(C_\alpha\delta^\alpha\). Indeed the denominator has a uniform positive lower bound by integrating over the middle third of \((0,z)\); the numerator has \(z-t\in[1/2,3]\) and \(h(t)\le C_\alpha t^{\alpha-1}\).

Fix \(\beta_1>0\) and take \(\beta_2\to\infty\) with \(\delta=\beta_2^{-1/2}\). Markov's inequality on the original Beta variable of mean \(\alpha/(\alpha+\beta_2)\) shows \(\Pr_P(Y_2>\delta)\to0\), since \(1-e^{-\delta}\) is asymptotic to \(\delta\). The event \(A_\delta=\{Y_2\le\delta,\ 1\le Z\le3\}\) therefore has alternative probability bounded away from zero, by restricting \(Y_1\) to \([3/2,5/2]\). Under the law \(\widetilde Q\) which uses the actual \(P_Z\) marginal but the conditional null law given \(Z\), that probability is at most \(C_\alpha\delta^\alpha\). Then
\[
 G_{\rm cond}=D(P\|\widetilde Q)\ge
 d\big(P(A_\delta)\,\|\,\widetilde Q(A_\delta)\big)\longrightarrow+\infty .
\]
The inequality is the binary coarse graining of KL. The divergence follows from the lower bound \(p\log(1/q)-\log 2\). For sufficiently large finite \(\beta_2\), this is larger than \(G_{\rm mix}\). Thus the claimed general Beta ordering is false even for each fixed shape. For \(\alpha=1\), the gamma scale proof also applies with shape \(1\), and gives strict reversal at all unequal rates.

## Priority and reuse boundary

The exact algebraic KL identity is the decomposition behind the paper's Theorems 2 and 3 and its local Corollary 1. The new step is the strict convexity test for the sum log likelihood, applied to a stochastic coupling comparing the independent same-mixture sum with the heterogeneous sum. The source's order is over the full model in its definition, not confined to the plotted finite parameter rectangle. It gives no proof of the geometric or Gaussian blue ranks. A check of the source's Appendix D, author/citing searches, directed preprint and GitHub/Lean searches did not locate a same-contract theorem. The proof uses the exact statistic of the source; computing the conditional Gaussian e-value using the untransformed raw sum would change the null and is not used here.
