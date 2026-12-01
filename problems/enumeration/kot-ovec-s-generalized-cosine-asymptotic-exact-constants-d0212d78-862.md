# Kotěšovec's generalized-cosine asymptotic: exact constants

**Independently checked answer**

## Original problem

Prove or refute the printed leading asymptotic scale and identify the exact constant replacing the numerical approximation. Include an improved remainder if obtained.

Fixed exponent 6, C(x) is derivative of inverse of integral of (1−x^6)^(-1/6) normalized at 0. A258926(n)=(6n)![x^(6n)]C(x), n→∞.

[Vaclav Kotěšovec 2026-09-01 numerical asymptotic constant attached to C=S′](https://oeis.org/A258926)

## Result

**Theorem.** For every fixed integer $m\ge3$, with $\alpha=1/(m-1)$ and $R=\pi/(m\sin(\pi/m))$, the exact constant on Kotěšovec's printed scale is

$$
c_m=\frac{\sqrt m\,((m-1)R/m)^\alpha}
{(2\pi)^{(m-1)/2}|\Gamma(-\alpha)|}.
$$

The relative expansion is $1+d_m/n+O(n^{-1-\alpha})$, where

$$
d_m=\frac1m\left(\frac{\alpha(\alpha+1)}2+\frac1{12}\right).
$$

Here the implicit constant is allowed to depend on the fixed $m$. In particular,

$$
a_6(n)=-
\frac{\sqrt{3}(5\pi/18)^{1/5}}{20\pi^{5/2}\Gamma(4/5)}
\frac{2^{6n+3}3^{12n}n^{6n-7/10}}{\pi^{6n-3}e^{6n}}
\left(1+\frac{61}{1800n}+O(n^{-6/5})\right).
$$

The leading constant is $0.0041379643533234856\ldots$. For m=4 and 5 it simplifies to the two gamma expressions printed in the original comment.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
