# Strict central-dimension monotonicity of Qiu's H-type Pleijel bound

[Research question card](../../../problems/graphs-and-geometry/strict-central-dimension-monotonicity-of-qiu-s-h-type-pleijel-bound-14a742bc-c6e.md)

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

## Proof and verification

Original: Yaozhong Qiu, *A note on the Pleijel theorem for H-type groups*, [arXiv:2510.19381v1, §2, paragraph between (2.6) and (2.7)](https://arxiv.org/html/2510.19381v1#S2), and [Complex Analysis and Operator Theory 20 (2026), article 119](https://link.springer.com/article/10.1007/s11785-026-01966-w). Qiu states the numerical evidence for decrease in \(m\) uniformly in \(n\), with the original infinite series. The first-term truncation bound has its own monotonicity (2.7), insufficient by itself for this question.

**Scope.** 所有整数 \(n,m\ge1\)，包括数值式定义良好但未必对应可实现 H 型群的参数。使用原无限和，证明 \(\widetilde\gamma_{n,m+1}<\widetilde\gamma_{n,m}\)。

Write \(\ell=n+m\), \(C_{n,m}=n^\ell c_{n,m}\), and \(\overline\gamma_{n,m}=C_{n,m}\widetilde\gamma_{n,m}\) as in the source. The proof proceeds via a common Mellin-integral ratio for the full sum.

## 1. The series quotient and two simultaneous comparisons

The gamma integral and the nonnegative binomial series give
\[
 c_{n,m}
 =\frac{1}{2^n\Gamma(\ell)}\int_0^\infty
      t^{m-1}\left(\frac{t}{\sinh t}\right)^n\,dt.
\]
In fact \(\sum_{k\ge0}\binom{k+n-1}{n-1}\exp(-(2k+n)t)=(2\sinh t)^{-n}\). Let \(\mathbb E_{n,m}\) denote expectation under the probability density proportional to the displayed integrand. Then
\[
 \frac{C_{n,m}}{C_{n,m+1}}=\frac{\ell}{n\,\mathbb E_{n,m} t}.
 \tag{1}
\]
The two elementary inequalities
\[
 \coth t-\frac1t\le1,\qquad
 \coth t-\frac1t\le\frac t3\qquad(t>0)
\]
give two different lower bounds on this *same* mean. The first follows from \(e^{2t}-1>2t\). For the second, expand \((1+t^2/3)\sinh t-t\cosh t\). For \(j\ge1\), the coefficient of \(t^{2j+1}\) multiplied by \((2j+1)!\) is \(4j(j-1)/3\); the coefficient of \(t\) is zero. Thus the expression is nonnegative. Compare our density with those proportional to \(t^{m-1}e^{-nt}\) and \(t^{m-1}e^{-nt^2/6}\). In both comparisons the log of the density ratio is increasing, since its derivative equals the comparator's potential derivative minus \(n(\coth t-1/t)\). An increasing likelihood ratio gives an increasing comparison of the means: with the comparator measure normalized, subtract the product of the two means from the mean of the product of \(t\) and the likelihood ratio; the covariance is nonnegative by integrating the product of their differences at two independent points. Consequently
\[
 \mathbb E_{n,m}t\ \ge\ \max\left\{\frac{m}{n},
     \sqrt{\frac6n}\ \frac{\Gamma((m+1)/2)}{\Gamma(m/2)}\right\}.
 \tag{2}
\]

## 2. Uniform analytic regimes

The source's exact ratio before applying its (2.7), with its index replaced by \(m+1\), is
\[
 \frac{\overline\gamma_{n,m+1}}{\overline\gamma_{n,m}}
 =4\,\frac{(\ell+1)(\ell-1)^\ell}{\ell^{\ell+2}}\,
       A_m B_{n,m},\quad
 A_m=\frac{\Gamma((m+1)/2)}{\Gamma(m/2)},\quad
 B_{n,m}=\frac{\Gamma(n+(m+2)/2)}{\Gamma(n+(m+1)/2)} .
\]
Use Cauchy–Schwarz in the gamma integral to get \(\Gamma(x+1/2)/\Gamma(x)\le\sqrt x\) for \(x>0\). Thus \(B_{n,m}\le\sqrt{n+(m+1)/2}\) and \(A_m\le\sqrt{m/2}\). For the second lower bound in (2), retain \(A_m\) exactly so that it cancels. Using both bounds in (1) gives the combined inequality
\[
 \left(\frac{\widetilde\gamma_{n,m+1}}{\widetilde\gamma_{n,m}}\right)^2
 \le
 4\left(1+\frac1\ell\right)^2
       \left(1-\frac1\ell\right)^{2\ell}
       \frac{2n+m+1}{\max(3n,m)} .
\]
Since \(\log(1-1/\ell)\le-1/\ell-1/(2\ell^2)\) and \((1+x)e^{-x}\le1\) for \(x\ge0\), this is at most
\[
 \frac4{e^2}\left(1+\frac1\ell\right)
       \frac{2n+m+1}{\max(3n,m)}.
 \tag{3}
\]
For fixed \(n\), the expression without \(4/e^2\) increases up to \(m=3n\) and decreases thereafter. Indeed below \(3n\) it is \((\ell+n+2+(n+1)/\ell)/(3n)\), with positive derivative for \(\ell\ge n+1\). Above \(3n\) it is the product of the two decreasing positive factors \(1+1/(n+m)\) and \(1+(2n+1)/m\). Since \(e>19/7\) by its partial sum through \(1/5!\), for all \(n\ge5\) the squared ratio is at most
\[
 \frac{196}{361}\left(1+\frac1{20}\right)\frac{5+1/5}{3}
 =\frac{8918}{9025}<1.
\]
For \(n\le4,\ m\ge20\), (3) gives a squared ratio bounded by
\[
 \frac{196}{361}\frac{22}{21}\frac{29}{20}
 =\frac{4466}{5415}<1.
\]

## 3. Remaining exact finite box

For \(1\le n\le4,\ 1\le m\le19\), bound \(c_{n,m}\) below by its sum through \(k=K=64\) and above by adding
\[
 \frac{1}{2^{m+1}(n-1)!\,m K^m}.
\]
Indeed, for \(k>K\) the binomial coefficient is at most \((2k)^{n-1}/(n-1)!\), so the summand is at most \((2k)^{-m-1}/(n-1)!\); then use the integral test from \(K\). In the exact gamma product in the upper-bound quotient,
\[
 A_m B_{n,m}
 =\frac{m+2n}{2}
   \prod_{j=0}^{n-1}\frac{m+2j}{m+1+2j}.
\]
This is rational. Multiplying the exact \(\overline\gamma\) quotient by the upper bound for \(c_{n,m}/(n c_{n,m+1})\) gives an exact rational upper estimate for the full quotient. The embedded certificate verifies that the largest of these 76 upper estimates occurs at \(n=4,m=1\) and is below \(9/10\). This proves strict inequality also in the remaining cases and completes the original all-integer claim.

## Prior and evidence

Qiu's §2 monotonicity in the other index \(n\) compares summands in the same series. The next source paragraph explicitly flags lack of a lower bound for the analogous summand quotient when varying \(m\). Equation (2.7) works only for the first-term truncation. The published Springer preview confirms the published article and the main Pleijel bound, but exact conjecture wording and normalizations were read from the full arXiv v1. [Frank–Helffer, J. Éc. polytech. Math. 12 (2025), §7](https://doi.org/10.5802/jep.305) treats Heisenberg groups and Euclidean factors, not this change of central dimension in the original sequence. [Qiu's author page](https://sites.google.com/view/yaozhongwqiu/home/research) lists the same work; public arXiv, journal, author and exact GitHub code/issue/PR/commit or Lean searches did not locate a same-contract proof. The load-bearing addition is the joint gamma/Gaussian lower mean bound for the Mellin density, controlling the exact sum instead of truncating it on the infinite parameter domain. The certificate uses Python's rational arithmetic only. Full author evidence.

## Exact certificate

```python
"""Exact certificate for the 76 pairs outside the analytical ranges."""
from fractions import Fraction
from functools import cache
from math import comb, factorial


@cache
def c_bounds(n, m):
    cutoff = 64
    lower = sum(
        (
            Fraction(comb(k+n-1, n-1), (2*k+n)**(n+m))
            for k in range(cutoff+1)
        ),
        Fraction(0),
    )
    tail = Fraction(1, 2**(m+1)*factorial(n-1)*m*cutoff**m)
    return lower, lower+tail


def bar_ratio(n, m):
    ell = n+m
    gamma_product = Fraction(m+2*n, 2)
    for j in range(n):
        gamma_product *= Fraction(m+2*j, m+1+2*j)
    return 4*Fraction((ell+1)*(ell-1)**ell, ell**(ell+2))*gamma_product


def upper_ratio(n, m):
    return bar_ratio(n, m)*c_bounds(n, m)[1]/(n*c_bounds(n, m+1)[0])


def main():
    assert Fraction(196, 361)*Fraction(21, 20)*Fraction(26, 15) == Fraction(8918, 9025) < 1
    assert Fraction(196, 361)*Fraction(22, 21)*Fraction(29, 20) == Fraction(4466, 5415) < 1
    upper, n, m = max(
        (upper_ratio(n, m), n, m)
        for n in range(1, 5)
        for m in range(1, 20)
    )
    assert upper < Fraction(9, 10)
    print(f"All 76 finite pairs satisfy the exact strict bound 9/10. Largest certified upper: n={n}, m={m}.")


if __name__ == "__main__":
    main()

```
