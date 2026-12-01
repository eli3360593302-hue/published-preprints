# Strict central-dimension monotonicity of Qiu's H-type Pleijel bound

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/strict-central-dimension-monotonicity-of-qiu-s-h-type-pleijel-bound-14a742bc-c6e.md)

**Independently checked answer**

## Original problem

For every pair of positive integers n,m, let c_{n,m}=\sum_{k\geq0}\binom{k+n-1}{k}(2k+n)^{-(n+m)} and let \widetilde{\gamma}_{n,m}=2^{-(n-m+1)}\frac{n+m}{n^{n+m}(n+m-1)^{n+m}}\frac{\Gamma(m/2)\Gamma(2n+m)}{\Gamma(n+m/2)}\frac1{c_{n,m}}, the Sobolev/Weyl upper-bound constant for the Pleijel nodal-domain ratio of an H-type group $\mathbb G\cong\mathbb R^{2n}\times\mathbb R^m$. Although \widetilde{\gamma}_{n,m} is proved to decrease in n for every fixed m\geq1, is it true that \widetilde{\gamma}_{n,m+1}\leq\widetilde{\gamma}_{n,m} for every n,m\geq1, with a proof uniform in n?

Monotone decreasing in n proved in the source; Pleijel gamma<1 holds except (n,m) in {(1,1),(2,1),(3,1),(2,2)}.

[Section 2, Proof of main result](https://arxiv.org/abs/2510.19381)

## Result

The gamma integral and the nonnegative binomial series give

$$
c_{n,m}
 =\frac{1}{2^n\Gamma(\ell)}\int_0^\infty
      t^{m-1}\left(\frac{t}{\sinh t}\right)^n\,dt.
$$

In fact $\sum_{k\ge0}\binom{k+n-1}{n-1}\exp(-(2k+n)t)=(2\sinh t)^{-n}$. Let $\mathbb E_{n,m}$ denote expectation under the probability density proportional to the displayed integrand. Then

$$
\frac{C_{n,m}}{C_{n,m+1}}=\frac{\ell}{n\,\mathbb E_{n,m} t}.
 \tag{1}
$$

The two elementary inequalities

$$
\coth t-\frac1t\le1,\qquad
 \coth t-\frac1t\le\frac t3\qquad(t>0)
$$

give two different lower bounds on this *same* mean. The first follows from $e^{2t}-1>2t$. For the second, expand $(1+t^2/3)\sinh t-t\cosh t$. For $j\ge1$, the coefficient of $t^{2j+1}$ multiplied by $(2j+1)!$ is $4j(j-1)/3$; the coefficient of $t$ is zero. Thus the expression is nonnegative. Compare our density with those proportional to $t^{m-1}e^{-nt}$ and $t^{m-1}e^{-nt^2/6}$. In both comparisons the log of the density ratio is increasing, since its derivative equals the comparator's potential derivative minus $n(\coth t-1/t)$. An increasing likelihood ratio gives an increasing comparison of the means: with the comparator measure normalized, subtract the product of the two means from the mean of the product of $t$ and the likelihood ratio; the covariance is nonnegative by integrating the product of their differences at two independent points. Consequently

$$
\mathbb E_{n,m}t\ \ge\ \max\left\{\frac{m}{n},
     \sqrt{\frac6n}\ \frac{\Gamma((m+1)/2)}{\Gamma(m/2)}\right\}.
 \tag{2}
$$

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
